from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from .fetch.bangumi import BangumiSource
from .fetch.nhk import NHKTimetableSource
from .fetch.nhk_world import NHKWorldSource
from .fetch.weathernews import WeathernewsSource
from .fetch.skyperfectv import SkyPerfectVSource
from .fetch.rchannel import ChannelAbsentFromGrid, RChannelSource
from .fetch.fastv import ChannelAbsentFromPlayer, FastVSource
from .models import XmltvChannel
from .inventory import reconcile, mark_validated, save as save_inventory
from .normalize import deduplicate
from .playlist import find_configured_channel, load_playlist
from .translate import TranslationEngine, load_json_yaml
from .validate import validate_feed
from .xmltv import build_xmltv, write_xmltv

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PLAYLIST = "https://skinred78.github.io/jp-iptv-epg/jp-playlist.m3u"


def build(args: argparse.Namespace) -> dict:
    all_configs = load_json_yaml(ROOT / "config/channels.yaml")["channels"]
    selected_keys = set(args.channel or [])
    configs = {
        key: value
        for key, value in all_configs.items()
        if value.get("enabled", True) and (not selected_keys or key in selected_keys)
    }
    unknown = selected_keys - set(all_configs)
    if unknown:
        raise RuntimeError(f"Unknown channel config key(s): {', '.join(sorted(unknown))}")
    if not configs:
        raise RuntimeError("No enabled channels selected")
    playlist_channels = load_playlist(args.playlist)
    active_playlist_ids = {channel.tvg_id for channel in playlist_channels}
    configs = {key: value for key, value in configs.items()
               if value["expected_tvg_id"] in active_playlist_ids}
    if not configs:
        raise RuntimeError("No enabled configured channels are present in the active playlist")

    inventory_playlist = getattr(args, "inventory_playlist", None) or args.playlist
    inventory_channels = playlist_channels if inventory_playlist == args.playlist else load_playlist(inventory_playlist)
    inventory_path = ROOT / "config/channel_status.json"
    previous_inventory = load_json_yaml(inventory_path) if inventory_path.exists() else {}
    inventory = reconcile(inventory_channels, all_configs, previous_inventory)
    inventory["playlist_url"] = inventory_playlist
    save_inventory(inventory, inventory_path)
    now = datetime.now(timezone.utc)
    programmes = []
    xmltv_channels: list[XmltvChannel] = []
    expected_ids: set[str] = set()
    playlist_ids: set[str] = set()
    source_names: set[str] = set()
    unavailable_channels: dict[str, str] = {}
    for key, config in configs.items():
        playlist_channel = find_configured_channel(
            playlist_channels, name=config["playlist_name"],
            expected_id=config["expected_tvg_id"],
            aliases=tuple(config.get("live_playlist_aliases", ())))
        expected_id = config["expected_tvg_id"]
        if playlist_channel.tvg_id != expected_id:
            raise RuntimeError(
                f"Playlist changed for {key}: tvg-id is {playlist_channel.tvg_id!r}, expected {expected_id!r}. "
                "Refusing to generate a mismatched feed."
            )
        source_factories = {"nhk": NHKTimetableSource, "bangumi": BangumiSource,
                            "nhk_world": NHKWorldSource, "weathernews": WeathernewsSource,
                            "skyperfectv": SkyPerfectVSource, "rchannel": RChannelSource,
                            "fastv": FastVSource}
        try:
            source_options = dict(config["source_options"])
            if config["source"] == "rchannel":
                source_options["playlist_stream_url"] = playlist_channel.url
            if config["source"] == "fastv":
                source_options["playlist_stream_url"] = playlist_channel.url
            source = source_factories[config["source"]](**source_options)
        except KeyError as exc:
            raise RuntimeError(f"Unsupported source {config['source']!r} for {key}") from exc
        try:
            channel_programmes = source.fetch(channel_id=playlist_channel.tvg_id, now=now, days=args.days)
        except (ChannelAbsentFromGrid, ChannelAbsentFromPlayer) as exc:
            unavailable_channels[expected_id] = str(exc)
            continue
        source_names.add(source.name)
        programmes.extend(channel_programmes)
        expected_ids.add(expected_id)
        playlist_ids.add(playlist_channel.tvg_id)
        xmltv_channels.append(
            XmltvChannel(
                channel_id=playlist_channel.tvg_id,
                display_name_en=config["display_name_en"],
                display_name_ja=config["display_name_ja"],
                icon_url=playlist_channel.tvg_logo,
            )
        )
    if not xmltv_channels:
        raise RuntimeError("No selected channel has a current schedule")
    programmes = deduplicate(programmes)
    translator = TranslationEngine(
        title_overrides_path=ROOT / "config/title_overrides.yaml",
        translation_overrides_path=ROOT / "config/translation_overrides.yaml",
        cache_path=ROOT / "cache/translations.json",
        description_limit=args.description_chars,
    )
    translator.enrich(programmes)

    tree = build_xmltv(
        programmes,
        channels=xmltv_channels,
    )
    output_path = ROOT / args.output
    result = validate_feed(
        tree,
        expected_channel_ids=expected_ids,
        playlist_channel_ids=playlist_ids,
        now=datetime.now(timezone.utc),
    )
    write_xmltv(tree, output_path)
    mark_validated(inventory, all_configs, result)
    for record in inventory["channels"]:
        if record["tvg_id"] in unavailable_channels:
            record["status"] = "pending"
            record["reason"] = unavailable_channels[record["tvg_id"]] + "; exact stream schedule awaits source restoration."
            record.pop("validated_at", None)
            record.pop("validation", None)
    if unavailable_channels:
        from collections import Counter
        inventory["totals"] = dict(Counter(row["status"] for row in inventory["channels"] if row["present"]))
    save_inventory(inventory, inventory_path)
    result.update(
        {
            "channel_ids": sorted(expected_ids),
            "sources": sorted(source_names),
            "output": str(output_path),
            "unavailable_channels": unavailable_channels,
        }
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Build an English-first Japanese XMLTV feed")
    parser.add_argument("--playlist", default=DEFAULT_PLAYLIST, help="Active playlist used to select channels for EPG generation")
    parser.add_argument(
        "--inventory-playlist",
        default=None,
        help="Optional full upstream playlist used only for inventory reconciliation",
    )
    parser.add_argument(
        "--channel",
        action="append",
        help="Channel config key to build; repeat for multiple. Defaults to every enabled channel.",
    )
    parser.add_argument("--days", type=int, default=1, help="Upcoming days to retain (default: 1)")
    parser.add_argument("--description-chars", type=int, default=48, help="Japanese characters sent for English summary MT")
    parser.add_argument("--output", default="output/epg.xml")
    args = parser.parse_args()
    result = build(args)
    def printable(value):
        if isinstance(value, datetime):
            return value.isoformat()
        if isinstance(value, dict):
            return {key: printable(item) for key, item in value.items()}
        if isinstance(value, list):
            return [printable(item) for item in value]
        return value

    printable = printable(result)
    print(json.dumps(printable, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
