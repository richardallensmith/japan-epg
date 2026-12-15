# 2026-12-15 nightly live EPG review

The confirmed-live playlist contains 45 channels. The 48-hour build validated current schedules for 42. Three R Channel streams remain without usable programme data: `rch_34`, `rch_74`, and the newly absent `rch_114`.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent from Rakuten's dated grid for December 14–19. Same-title record 138 has a different manifest URL. |
| `rch_74` | 麻雀 | Exact ID absent for December 14–19. Same-title record 139 has a different manifest URL. |
| `rch_114` | 九州・沖縄　街ネタ | Exact ID absent for December 14–19. Same-title record 141 has a different manifest URL. |

[Rakuten's official dated grid](https://channel.rakuten.co.jp/schedule) supplies timed programmes for the same-title records, but neither their IDs nor their manifest URLs match the confirmed-live streams. No schedule was transferred by name. The existing exact-ID mappings remain enabled so they can recover automatically if matching grid rows return.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was established for the three exact live streams.
- Dead or unpublished channels touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 3,998 programmes across 42 validated live channels, including 3,985 current or future entries. The three absent-grid streams were omitted from XMLTV and marked pending in the reconciled status file. The build checked December 14–18; the manual identity review also checked December 19.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: same-title records 138, 139, and 141 cannot be assigned to the live streams without evidence linking their different IDs and manifest URLs.
- Remaining live channels without EPG coverage: `rch_34`, `rch_74`, and `rch_114`.
