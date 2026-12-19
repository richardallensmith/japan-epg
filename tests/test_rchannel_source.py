"""Pinned R Channel identities and actual dated programme rows from 2026-10-27."""
import json
import unittest
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

from src.fetch.base import SourceError
from src.fetch.rchannel import ChannelAbsentFromGrid, JST, RChannelSource
from src.playlist import load_playlist, find_configured_channel

ROOT = Path(__file__).resolve().parents[1]


class RChannelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads((ROOT / "tests/fixtures/rchannel_rows.json").read_text())
        cls.configs = json.loads((ROOT / "config/channels.yaml").read_text())["channels"]
        cls.playlist = load_playlist(str(ROOT / "output/japan-live.m3u"))

    def test_each_identity_has_current_source_programmes(self):
        now = datetime(2026, 10, 27, 0, 1, tzinfo=JST)
        with patch.object(RChannelSource, "_page", return_value=self.rows):
            for key, config in self.configs.items():
                if config["source"] != "rchannel" or config["source_options"]["source_channel_id"] not in {row["id"] for row in self.rows}:
                    continue
                with self.subTest(channel=key):
                    channel_id = config["expected_tvg_id"]
                    live = [channel for channel in self.playlist if channel.tvg_id == channel_id]
                    if live:
                        playlist = find_configured_channel(self.playlist, name=config["playlist_name"],
                                                           expected_id=channel_id,
                                                           aliases=tuple(config.get("live_playlist_aliases", ())))
                        stream_url = playlist.url
                    else:
                        # Keep testing the historical source identity when stream
                        # health omits this channel from today's live playlist.
                        fixture_row = next(row for row in self.rows if row["id"] == config["source_options"]["source_channel_id"])
                        stream_url = fixture_row["manifestUrl"]
                    source = RChannelSource(**config["source_options"], playlist_stream_url=stream_url)
                    programmes = source.fetch(channel_id=channel_id, now=now, days=1)
                    self.assertGreaterEqual(len(programmes), 3)
                    self.assertGreater(programmes[-1].stop, now)
                    self.assertTrue(all(p.channel_id == channel_id for p in programmes))
                    field = "title_en" if config["source_options"].get("source_language") == "en" else "title_ja"
                    self.assertTrue(all(getattr(p, field) for p in programmes))
                    self.assertTrue(all(a.stop <= b.start for a, b in zip(programmes, programmes[1:])))

    def test_stream_or_source_id_change_is_rejected(self):
        config = self.configs["rchannel_ntv_news"]
        now = datetime(2026, 10, 27, 0, 1, tzinfo=JST)
        with patch.object(RChannelSource, "_page", return_value=self.rows):
            source = RChannelSource(**config["source_options"], playlist_stream_url="https://wrong.example/stream")
            with self.assertRaisesRegex(SourceError, "identity or stream changed"):
                source.fetch(channel_id="rch_47", now=now, days=1)
            playlist = find_configured_channel(self.playlist, name=config["playlist_name"],
                                               expected_id=config["expected_tvg_id"])
            source = RChannelSource(**config["source_options"], playlist_stream_url=playlist.url)
            with self.assertRaisesRegex(SourceError, "differs from playlist ID"):
                source.fetch(channel_id="rch_48", now=now, days=1)

    def test_exact_id_absent_from_entire_grid_is_distinct_from_partial_gap(self):
        source = RChannelSource(source_channel_id=35, source_title="パチンコ・パチスロ",
                                playlist_stream_url="https://example.org/stream")
        now = datetime(2026, 11, 19, 12, 0, tzinfo=JST)
        with patch.object(RChannelSource, "_page", return_value=[]):
            with self.assertRaises(ChannelAbsentFromGrid):
                source.fetch(channel_id="rch_35", now=now, days=1)
        row = {"id": 35, "title": "パチンコ・パチスロ",
               "manifestUrl": "https://example.org/stream", "programs": [{}, {}, {}]}
        with patch.object(RChannelSource, "_page", side_effect=[[], [row], [], []]):
            with self.assertRaisesRegex(SourceError, "missing or duplicated"):
                source.fetch(channel_id="rch_35", now=now, days=1)

    def test_material_source_overlap_is_rejected(self):
        rows = deepcopy(self.rows)
        channel = next(row for row in rows if row["id"] == 47)
        channel["programs"][0]["end"] = "2026-10-27T01:00:02.000+09:00"
        config = self.configs["rchannel_ntv_news"]
        playlist = find_configured_channel(self.playlist, name=config["playlist_name"],
                                           expected_id=config["expected_tvg_id"])
        source = RChannelSource(**config["source_options"], playlist_stream_url=playlist.url)
        with patch.object(RChannelSource, "_page", return_value=rows):
            with self.assertRaisesRegex(SourceError, "overlapping programmes"):
                source.fetch(channel_id="rch_47", now=datetime(2026, 10, 27, 0, 1, tzinfo=JST), days=1)

    def test_reuters_conflicting_pair_is_omitted_without_changing_times(self):
        rows = deepcopy(self.rows)
        channel = next(row for row in rows if row["id"] == 120)
        channel["programs"][0]["end"] = "2026-10-27T03:00:00.000+09:00"
        config = self.configs["rchannel_reuters_60"]
        playlist = find_configured_channel(self.playlist, name=config["playlist_name"],
                                           expected_id=config["expected_tvg_id"])
        source = RChannelSource(**config["source_options"], playlist_stream_url=playlist.url)
        with patch.object(RChannelSource, "_page", return_value=rows):
            programmes = source.fetch(channel_id="rch_120", now=datetime(2026, 10, 27, 0, 1, tzinfo=JST), days=1)
        self.assertNotIn(datetime(2026, 10, 27, 0, 0, tzinfo=JST), [p.start for p in programmes])
        self.assertNotIn(datetime(2026, 10, 27, 2, 0, tzinfo=JST), [p.start for p in programmes])
        self.assertIn(datetime(2026, 10, 27, 4, 0, tzinfo=JST), [p.start for p in programmes])
        self.assertTrue(all(a.stop <= b.start for a, b in zip(programmes, programmes[1:])))

    def test_expansion_rows_pin_each_live_channel_and_stream(self):
        rows = json.loads((ROOT / "tests/fixtures/rchannel_expansion_rows.json").read_text())
        by_id = {row["id"]: row for row in rows}
        now = datetime(2026, 10, 28, 0, 1, tzinfo=JST)
        with patch.object(RChannelSource, "_page", return_value=rows):
            for key, config in self.configs.items():
                if config["source"] != "rchannel" or config["source_options"]["source_channel_id"] not in by_id:
                    continue
                with self.subTest(channel=key):
                    channel_id = config["expected_tvg_id"]
                    fixture_row = by_id[config["source_options"]["source_channel_id"]]
                    self.assertEqual(channel_id, f"rch_{fixture_row['id']}")
                    self.assertEqual(config["source_options"]["source_title"], fixture_row["title"])
                    live = [channel for channel in self.playlist if channel.tvg_id == channel_id]
                    if live:
                        playlist = find_configured_channel(self.playlist, name=config["playlist_name"],
                                                           expected_id=channel_id,
                                                           aliases=tuple(config.get("live_playlist_aliases", ())))
                        stream_url = playlist.url
                    else:
                        # Historical mappings remain testable when stream health removes
                        # their channel from the current confirmed-live playlist.
                        stream_url = fixture_row["manifestUrl"]
                    source = RChannelSource(**config["source_options"], playlist_stream_url=stream_url)
                    programmes = source.fetch(channel_id=channel_id, now=now, days=1)
                    self.assertGreaterEqual(len(programmes), 3)
                    self.assertEqual(fixture_row["programs"][0]["title"],
                                     programmes[0].title_ja)
                    with self.assertRaisesRegex(SourceError, "identity or stream changed"):
                        RChannelSource(**config["source_options"], playlist_stream_url="https://wrong.example/").fetch(
                            channel_id=channel_id, now=now, days=1)

    def test_bloomberg_tv_plus_uses_exact_english_feed(self):
        row = json.loads((ROOT / "tests/fixtures/rchannel_bloomberg_2026-11-02.json").read_text())
        config = self.configs["rchannel_bloomberg_tv_plus"]
        # The stream may be absent from the confirmed-live playlist; retain
        # its historical source mapping and test the pinned source identity.
        self.assertEqual("rch_70", config["expected_tvg_id"])
        self.assertEqual(70, row["id"])
        self.assertEqual(config["source_options"]["source_title"], row["title"])
        now = datetime(2026, 11, 2, 0, 1, tzinfo=JST)
        with patch.object(RChannelSource, "_page", return_value=[row]):
            source = RChannelSource(**config["source_options"], playlist_stream_url=row["manifestUrl"])
            programmes = source.fetch(channel_id=config["expected_tvg_id"], now=now, days=0)
            self.assertEqual(8, len(programmes))
            self.assertEqual(row["programs"][0]["title"], programmes[0].title_en)
            self.assertTrue(all(p.title_en and not p.title_ja for p in programmes))
            with self.assertRaisesRegex(SourceError, "identity or stream changed"):
                RChannelSource(**config["source_options"], playlist_stream_url="https://wrong.example/").fetch(
                    channel_id=config["expected_tvg_id"], now=now, days=0)

    def test_unpublished_top_barca_and_fuel_tv_keep_exact_guide_identities(self):
        rows = json.loads((ROOT / "tests/fixtures/rchannel_unpublished_2026-12-19.json").read_text())
        by_id = {row["id"]: row for row in rows}
        self.assertEqual({64, 89}, set(by_id))
        now = datetime(2026, 12, 19, 12, 0, tzinfo=JST)
        with patch.object(RChannelSource, "_page", return_value=rows):
            for key in ("rchannel_top_barca", "rchannel_fuel_tv"):
                with self.subTest(channel=key):
                    config = self.configs[key]
                    channel_id = config["expected_tvg_id"]
                    source_id = config["source_options"]["source_channel_id"]
                    row = by_id[source_id]
                    self.assertEqual(channel_id, f"rch_{source_id}")
                    self.assertEqual(config["playlist_name"], row["title"])
                    self.assertEqual(config["source_options"]["source_title"], row["title"])
                    self.assertEqual("en", config["source_options"]["source_language"])
                    source = RChannelSource(**config["source_options"], playlist_stream_url=row["manifestUrl"])
                    programmes = source.fetch(channel_id=channel_id, now=now, days=0)
                    self.assertGreaterEqual(len(programmes), 3)
                    self.assertTrue(all(p.title_en for p in programmes))
                    self.assertGreater(programmes[-1].stop, now)
                    if source_id == 64:
                        self.assertTrue(any(p.description_ja for p in programmes))
                        self.assertTrue(all(not p.description_en for p in programmes))
                    else:
                        self.assertTrue(any(p.description_en for p in programmes))
                    with self.assertRaisesRegex(SourceError, "identity or stream changed"):
                        RChannelSource(**config["source_options"], playlist_stream_url="https://wrong.example/").fetch(
                            channel_id=channel_id, now=now, days=0)


if __name__ == "__main__":
    unittest.main()
