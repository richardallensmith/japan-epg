"""Fast TV's public player guide, pinned to the live stream identity."""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qs, urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from ..models import Programme
from .base import SourceError

JST = ZoneInfo("Asia/Tokyo")


class ChannelAbsentFromPlayer(SourceError):
    """The public player no longer lists this exact channel."""


class FastVSource:
    name = "Fast TV public player guide"
    base = "https://fastv-v2.routez.cloud/api/v2/fastv2/api/"
    # Public key embedded in the player on fastv.jp, not a user credential.
    app_key = "0FIpP%2BH3RDgE%2BOc5uU7cmA%3D%3D"
    _channels: list[dict] | None = None

    def __init__(self, *, source_channel_id: str, source_channel_name: str,
                 playlist_stream_url: str, timeout: int = 30):
        self.source_channel_id = source_channel_id
        self.source_channel_name = source_channel_name
        self.playlist_stream_url = playlist_stream_url
        self.timeout = timeout

    def _get(self, url: str) -> dict:
        try:
            request = Request(url, headers={"User-Agent": "Japan-EPG/1.0 (+XMLTV generator)"})
            with urlopen(request, timeout=self.timeout) as response:
                payload = json.load(response)
        except Exception as exc:
            raise SourceError(f"Fast TV request failed: {exc}") from exc
        if not isinstance(payload, dict) or payload.get("error") != 0:
            raise SourceError(f"Fast TV returned an unusable response: {url}")
        return payload

    def fetch(self, *, channel_id: str, now: datetime, days: int = 1) -> list[Programme]:
        if now.tzinfo is None:
            raise ValueError("now must be timezone-aware")
        if channel_id != f"fastch_v2_{self.source_channel_id}":
            raise SourceError("Fast TV source ID differs from playlist ID")
        if self._channels is None:
            payload = self._get(self.base + "getChannelList?did=null&app=" + self.app_key)
            if not isinstance(payload.get("channels"), list):
                raise SourceError("Fast TV returned no channel list")
            type(self)._channels = payload["channels"]
        matches = [row for row in self._channels if row.get("channel_id") == self.source_channel_id]
        if not matches:
            raise ChannelAbsentFromPlayer(f"Fast TV channel {self.source_channel_id} absent from public player list")
        if len(matches) != 1 or matches[0].get("channel_name") != self.source_channel_name:
            raise SourceError(f"Fast TV channel identity changed: {self.source_channel_id}")
        stream = matches[0].get("channel_url", "")
        stream = parse_qs(urlparse(stream).query).get("stream_url", [stream])[0]
        if not self._same_stream(stream):
            raise SourceError(f"Fast TV stream changed: {self.source_channel_id}")

        payload = self._get(self.base + "getWebProgramList/" + self.source_channel_id)
        rows = payload.get("epgs")
        if not isinstance(rows, list):
            raise SourceError(f"Fast TV has no guide for {self.source_channel_id}")
        limit = now.astimezone(JST) + timedelta(days=days, hours=5)
        programmes = []
        seen_rows = set()
        for row in rows:
            try:
                start = datetime.fromtimestamp(row["starttime"], timezone.utc).astimezone(JST)
                stop = datetime.fromtimestamp(row["endtime"], timezone.utc).astimezone(JST)
                title = " ".join(row["title"].split())
                asset_id = row["asset_id"]
            except (KeyError, TypeError, ValueError, OverflowError, AttributeError) as exc:
                raise SourceError(f"Fast TV has malformed guide data for {self.source_channel_id}") from exc
            if asset_id == "no_program_asset":
                continue
            if stop <= start or not title or not isinstance(asset_id, str) or not asset_id.startswith(self.source_channel_id.upper() + "_"):
                raise SourceError(f"Fast TV has invalid guide data for {self.source_channel_id}")
            if stop <= now or start >= limit:
                continue
            description = " ".join((row.get("description") or "").split())
            identity = (start, stop, title, asset_id, description)
            if identity in seen_rows:
                continue
            seen_rows.add(identity)
            programmes.append(Programme(channel_id=channel_id, start=start, stop=stop,
                                         title_ja=title, description_ja=description,
                                         source_id=asset_id, source_url="https://fastv.jp/"))
        programmes.sort(key=lambda p: (p.start, p.stop))
        if len(programmes) < 3 or programmes[0].start > now + timedelta(hours=6) or programmes[-1].stop < now + timedelta(hours=2):
            raise SourceError(f"Fast TV has insufficient current/future guide for {self.source_channel_id}")
        for current, following in zip(programmes, programmes[1:]):
            overlap = current.stop - following.start
            if overlap > timedelta(seconds=1):
                raise SourceError(f"Fast TV has overlapping guide entries for {self.source_channel_id}")
            if overlap > timedelta(0):
                # The player sometimes gives adjacent programmes a shared second.
                current.stop = following.start
        return programmes

    def _same_stream(self, guide_url: str) -> bool:
        if guide_url == self.playlist_stream_url:
            return True
        guide = urlparse(guide_url)
        playlist = urlparse(self.playlist_stream_url)
        # The player uses alternate CDN hosts for the same assembly path.
        # It also occasionally emits the unresolvable "liv2" typo; resolve
        # that one through the documented live2 host before comparing bytes.
        if (guide.scheme != "https" or playlist.scheme != "https"
                or guide.netloc not in {"live2.fastv.jp", "liv2.fastv.jp"}
                or playlist.netloc != "livetv.fastv.jp"
                or guide.path != playlist.path or guide.query != playlist.query
                or guide.fragment or playlist.fragment):
            return False
        try:
            def manifest(url: str) -> bytes:
                request = Request(url, headers={"User-Agent": "Japan-EPG/1.0 (+XMLTV generator)"})
                with urlopen(request, timeout=self.timeout) as response:
                    return response.read()

            checked_guide_url = (guide_url.replace("https://liv2.fastv.jp/", "https://live2.fastv.jp/", 1)
                                 if guide.netloc == "liv2.fastv.jp" else guide_url)
            source_manifest = manifest(checked_guide_url)
            return source_manifest.startswith(b"#EXTM3U\n") and source_manifest == manifest(self.playlist_stream_url)
        except Exception as exc:
            raise SourceError(f"Fast TV stream comparison failed: {self.source_channel_id}: {exc}") from exc
