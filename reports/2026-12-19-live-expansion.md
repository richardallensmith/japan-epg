# 2026-12-19 nightly live EPG review

The confirmed-live playlist contains 43 channels. The only live channel without usable current programme data is `rch_114` (九州・沖縄　街ネタ).

## Live candidate examined and unchanged

Rakuten's [official dated grid](https://channel.rakuten.co.jp/schedule) omitted exact channel ID 114 on December 18–23. It lists a same-title service under ID 141, but that service has a different manifest URL from the confirmed-live stream. No source evidence establishes that its timed programmes apply to `rch_114`. The existing ID 114 mapping remains enabled so coverage can resume automatically if the original grid entry returns.

## Upstream-only channels mapped

After deferring the sole live gap, two channels present in the [full upstream playlist](https://skinred78.github.io/jp-iptv-epg/jp-playlist.m3u) but absent from the confirmed-live playlist were mapped to exact Rakuten grid rows. TOP BARÇA (`rch_89`) and FUEL TV (`rch_64`) match their own official guide IDs, titles, and manifest URLs. FUEL TV publishes English titles with Japanese descriptions, so the adapter passes those descriptions through translation. A focused 48-hour XMLTV build validated 54 and 79 current/future programme entries, respectively. These mappings will be active automatically if their streams return to the confirmed-live playlist.

## Validation and changes

- New live EPG coverage: none; no trustworthy exact-stream guide was available for `rch_114`.
- Dead or unpublished upstream mappings added: `rch_89` and `rch_64`.
- `python3 -m unittest discover -v`: 89 tests passed.
- Required 48-hour live-playlist build: passed with 3,972 current/future programmes across 42 validated live channels. The build checked December 18–22; manual identity review also checked December 23.
- Focused 48-hour upstream build: passed for `rch_89` and `rch_64` with 133 current/future programmes. Its temporary XMLTV file was removed after validation.
- Files changed: `config/channels.yaml`, `config/channel_status.json`, `src/fetch/rchannel.py`, `tests/test_rchannel_source.py`, `tests/fixtures/rchannel_unpublished_2026-12-19.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: same-title guide record 141 cannot be assigned to `rch_114` because both its ID and stream URL differ.
- Remaining live channels without EPG coverage: `rch_114`.
