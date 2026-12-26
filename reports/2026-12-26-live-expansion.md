# 2026-12-26 nightly live EPG review

The confirmed-live playlist contains 43 channels. The 48-hour production build validated current/future programme data for 41. No new live mapping had sufficient source evidence today.

## Live candidates examined and unchanged

The existing exact-ID mappings for `rch_113` (ぷれいば！) and `rch_114` (九州・沖縄　街ネタ) remain enabled for automatic recovery. Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-26&platform=WEB) omitted IDs 113 and 114 on every checked date from December 25 through December 30. Same-title services under IDs 143 and 141 have timed programmes but publish different manifest URLs from the confirmed-live Amagi streams. Their schedules were not assigned to the live IDs by title alone. Both channels remain pending until an exact-stream guide is available.

## Other inventory review

The full upstream playlist contains 167 channels. The current Rakuten grid includes unmapped upstream IDs `rch_94`, `rch_75`, and `rch_85`, but their manifest URLs differ from the upstream playlist streams. IDs 75 and 85 also have different guide titles. No dead or unpublished channel mapping was changed; historical mappings remain in place.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 4,040 programmes across 41 validated channels, including 4,032 current or future entries. `rch_113` and `rch_114` were omitted from XMLTV and marked pending in the inventory.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, source adapter, fixture, test, or override changed.
- Source concern: Rakuten's IDs 143 and 141 cannot be assigned to live IDs 113 and 114 without evidence that their different streams carry the same schedules.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
