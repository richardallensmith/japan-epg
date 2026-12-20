# 2026-12-20 nightly live EPG review

The confirmed-live playlist contains 43 channels. All have enabled configurations, but only 42 currently produce validated programme data. The sole live gap is `rch_114` (九州・沖縄　街ネタ).

## Live candidate examined and unchanged

Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-20&platform=WEB) omitted exact channel ID 114 on every checked date from December 19 through December 24. Its same-title record 141 has timed programmes, but its manifest points to `kyushu-jp.fast.rakuten.tv`; the confirmed-live ID 114 stream points to `cdn-uw2-prod.tsv2.amagi.tv`. Neither the ID nor the stream URL matches. No trustworthy public schedule was established for the exact live stream, so no programme data was assigned to it. The historical ID 114 mapping stays enabled and will resume if its own grid entry returns.

## Other inventory review

After deferring the live gap, the full upstream playlist was compared with the current R Channel grid. Four unmapped upstream R Channel IDs appeared in the grid (`rch_94`, `rch_75`, `rch_85`, and `rch_36`), but each had a different manifest URL; the latter three also had different guide titles. None was mapped. Dead or unpublished channels touched: none. Existing historical mappings were preserved.

## Validation and changes

- New live EPG coverage: none; exact ID 114 has no current official grid row.
- `python3 -m unittest discover -v`: 89 tests passed.
- Required 48-hour live-playlist build: passed with 3,958 programmes across 42 validated channels, including 3,946 current or future entries. Its source window covered December 19–23; the manual identity review also checked December 24. `rch_114` was omitted from XMLTV and remains pending.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: the same-title Rakuten record 141 cannot be assigned to live `rch_114` because both the official ID and manifest URL differ.
- Remaining live channels without EPG coverage: `rch_114`.
