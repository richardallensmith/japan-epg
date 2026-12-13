# 2026-12-13 nightly live EPG review

The confirmed-live playlist contains 45 channels. Two lack current validated programme coverage. [Rakuten's official dated grid](https://channel.rakuten.co.jp/schedule) omitted both exact live IDs on every checked date, December 12–17. The production build requested December 12–16.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent; same-title grid record 138 uses a different manifest URL from the live Amagi stream. |
| `rch_74` | 麻雀 | Exact ID absent; same-title grid record 139 uses a different manifest URL from the live Amagi stream. |

Both existing exact-ID mappings remain enabled so they can resume coverage if their original grid rows return with matching streams and current timed listings. No same-title replacement schedule was assigned. A search found no public timed guide tied to either exact live stream.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was found for these two exact streams.
- Dead or unpublished channels touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 4,000 programmes across 43 validated live channels, including 3,995 current or future entries. The two absent-grid streams were omitted from XMLTV and marked pending in the reconciled status file.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten's same-title records have different IDs and manifest URLs. Their schedules cannot be safely mapped to the confirmed-live streams.
- Remaining live channels without EPG coverage: `rch_34` and `rch_74`.
