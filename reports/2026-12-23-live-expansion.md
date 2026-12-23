# 2026-12-23 nightly live EPG review

The confirmed-live playlist contains 43 channels. The 48-hour production build validated current/future programme data for 41. No new live mapping was supported today.

## Live candidates examined and unchanged

The existing exact-ID mappings for `rch_113` (ぷれいば！) and `rch_114` (九州・沖縄　街ネタ) remain enabled. Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-23&platform=WEB) omitted IDs 113 and 114 on every checked date from December 22 through December 26. Same-title records 143 and 141 publish timed programmes, but each points to a different manifest URL from its confirmed-live Amagi stream. No independent current schedule tied to either exact live stream was established, so neither replacement schedule was assigned by name alone. Both live channels remain pending until exact-source listings return or another trustworthy guide is found.

## Other inventory review

The full upstream playlist contains 167 channels. Three unmapped upstream R Channel IDs appeared in the December 23 grid: `rch_94` (NEW KPOP), `rch_75` (Golf Network), and `rch_85` (Kayo Pops). None matches the grid record's manifest URL; the latter two also have different guide titles. No dead or unpublished channel mapping was changed. Historical mappings remain in place for automatic recovery.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 3,969 programmes across 41 validated channels, including 3,956 current or future entries. `rch_113` and `rch_114` were omitted from XMLTV and marked pending in the inventory.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, source adapter, fixture, test, or override changed.
- Source concern: Rakuten's IDs 143 and 141 cannot be assigned to live IDs 113 and 114 without evidence that their different streams carry the same schedules.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
