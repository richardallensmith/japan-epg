# 2026-12-22 nightly live EPG review

The confirmed-live playlist contains 43 channels. The 48-hour production build validated current/future programme data for 41. Two live R Channel streams lack an exact-source schedule: `rch_113` (ぷれいば！) and `rch_114` (九州・沖縄　街ネタ). No new mapping was supported today.

## Live candidates examined and unchanged

Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-22&platform=WEB) omitted exact IDs 113 and 114 on every checked date from December 21 through December 25. It lists the similarly named services under IDs 143 and 141, respectively, with current timed programmes, but both use different manifest URLs from the confirmed-live Amagi streams. Searches found playlist references, not an independent timed guide tied to either exact stream. The existing exact-ID mappings remain enabled for automatic recovery; neither replacement schedule was assigned by title alone.

## Other inventory review

After both live gaps were deferred, the full upstream playlist was compared with the current R Channel grid. Three unmapped upstream IDs appeared in the grid: `rch_94`, `rch_75`, and `rch_85`. Each has a different manifest URL from its upstream stream; the latter two also have different guide titles. No dead or unpublished channel was changed, and historical mappings were preserved.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 3,975 programmes across 41 validated channels, including 3,969 current or future entries. `rch_113` and `rch_114` were omitted from XMLTV and marked pending in the inventory.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, source adapter, fixture, test, or override changed.
- Source concern: Rakuten's IDs 143 and 141 cannot be assigned to live IDs 113 and 114 without evidence that their different streams carry the same schedules.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
