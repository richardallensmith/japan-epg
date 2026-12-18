# 2026-12-18 nightly live EPG review

The confirmed-live playlist contains 45 channels. The 48-hour build validated current schedules for 42. Three R Channel streams remain without usable programme data: `rch_34`, `rch_74`, and `rch_114`.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent from Rakuten's dated grid for December 17–22. Same-title record 138 has a different manifest URL. |
| `rch_74` | 麻雀 | Exact ID absent for December 17–22. Same-title record 139 has a different manifest URL. |
| `rch_114` | 九州・沖縄　街ネタ | Exact ID absent for December 17–22. Same-title record 141 has a different manifest URL. |

[Rakuten's official dated grid](https://channel.rakuten.co.jp/schedule) publishes timed programmes for the same-title records, but neither their IDs nor their manifest URLs match the confirmed-live streams. No programme data was transferred by title. The three existing exact-ID mappings remain enabled so they can recover automatically if the exact streams return to the grid.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was established for these three exact streams.
- Dead or unpublished channel mappings touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 3,976 programmes across 42 validated live channels, including 3,961 current or future entries. The build checked December 17–21; manual identity review also checked December 22.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: same-title records 138, 139, and 141 cannot be assigned to the live streams without evidence linking their different IDs and manifest URLs.
- Remaining live channels without EPG coverage: `rch_34`, `rch_74`, and `rch_114`.
