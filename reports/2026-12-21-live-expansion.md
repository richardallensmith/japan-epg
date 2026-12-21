# 2026-12-21 nightly live EPG review

The confirmed-live playlist contains 43 channels. All have enabled configurations; 42 produced validated current/future programme data. The sole live gap is `rch_114` (九州・沖縄　街ネタ).

## Live candidate examined and unchanged

Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-21&platform=WEB) omitted exact channel ID 114 on every checked date from December 20 through December 24. Same-title record 141 has timed programmes but points to a different stream URL. The exact live ID 114 mapping stays enabled for automatic recovery; no programmes from ID 141 were assigned to it.

## Source repair and other inventory review

Fast TV's current `samri` guide lists `live2.fastv.jp` while the confirmed-live playlist uses `livetv.fastv.jp`. Both URLs have the same unique channel assembly path and returned identical HLS master manifests. The adapter now accepts only this channel's two hostnames with the exact same path and matching live manifest bytes. Other stream changes remain rejected. Current `samri` guide data produced 95 valid programme entries in the 48-hour build.

After deferring the live gap, the full upstream playlist was checked against the current R Channel grid. Four unmapped upstream IDs appeared (`rch_94`, `rch_75`, `rch_85`, and `rch_36`), but each grid manifest URL differed from the upstream stream URL. No dead or unpublished channels were changed. Existing historical mappings were preserved.

## Validation and changes

- New live EPG coverage: none; exact ID 114 has no current official grid row.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 3,920 programmes across 42 validated channels, including 3,911 current or future entries. The source window covered December 20–24. `rch_114` was omitted from XMLTV and remains pending.
- Files changed: `src/fetch/fastv.py`, `tests/test_fastv_source.py`, `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concerns: Rakuten's ID 141 cannot be assigned to live ID 114; Fast TV's `samri` CDN alias must keep returning matching manifests.
- Remaining live channels without EPG coverage: `rch_114`.
