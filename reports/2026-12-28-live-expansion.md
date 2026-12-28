# 2026-12-28 nightly live EPG review

The confirmed-live playlist contains 43 channels. All have enabled mappings, and the 48-hour production build validated current/future programme data for 41. No new live mapping had sufficient exact-source evidence today.

## Live candidates examined and unchanged

The existing mappings for `rch_113` (ぷれいば！) and `rch_114` (九州・沖縄　街ネタ) remain enabled for automatic recovery. Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-28&platform=WEB) omitted both exact IDs on every checked date from December 27 through January 1. Same-title grid entries under IDs 143 and 141 publish programmes but use different manifest URLs from the confirmed-live streams. Their programmes cannot be assigned to IDs 113 and 114 by title alone. Both channels remain pending until an exact-stream guide is available.

## Other inventory review

The full upstream playlist contains 167 channels. The current Rakuten grid lists unmapped upstream IDs `rch_94`, `rch_75`, and `rch_85`, but all three grid manifest URLs differ from their upstream playlist URLs. IDs 75 and 85 also have different guide titles. No dead or unpublished channel mapping was changed; historical mappings remain in place.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 4,015 programmes across 41 validated channels, including 4,008 current or future entries. `rch_113` and `rch_114` were omitted from XMLTV and marked pending in the inventory.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, source adapter, fixture, test, or override changed.
- Source concern: the guide entries under IDs 143 and 141 do not establish schedule identity for the different live streams under IDs 113 and 114.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
