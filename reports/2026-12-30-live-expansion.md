# 2026-12-30 nightly live EPG review

The confirmed-live playlist contains 43 channels. All have enabled mappings; the 48-hour production build validated current/future programme data for 41. No new live mapping had sufficient exact-stream schedule evidence today.

## Live candidates examined and unchanged

- `rch_113` (ぷれいば！): Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-30&platform=WEB) omitted exact ID 113 on every checked date from December 29 through January 2. Same-title ID 143 has a different manifest URL from the confirmed-live stream.
- `rch_114` (九州・沖縄　街ネタ): The same grid omitted exact ID 114 on those dates. Same-title ID 141 has a different manifest URL from the confirmed-live stream.

Neither same-title schedule establishes identity for the corresponding live stream. Both existing mappings remain enabled for automatic recovery and pending for current EPG.

## Other inventory review

The full upstream playlist contains 167 channels. The current Rakuten grid lists unmapped upstream IDs `rch_94`, `rch_75`, and `rch_85`, but each guide manifest URL differs from its upstream playlist URL. IDs 75 and 85 also have different guide titles. No dead or unpublished channel mapping was changed; historical mappings remain intact.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 3,905 programmes across 41 validated channels, including 3,894 current or future entries. `rch_113` and `rch_114` were omitted from XMLTV and marked pending in the inventory.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, source adapter, fixture, test, or override changed.
- Source concern: different guide IDs and stream URLs do not establish schedule identity for the exact live streams under IDs 113 and 114.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
