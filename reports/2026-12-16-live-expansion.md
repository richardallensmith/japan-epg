# 2026-12-16 nightly live EPG review

The confirmed-live playlist contains 45 channels. The 48-hour build validated current schedules for 42. Three R Channel streams remain without usable programme data: `rch_34`, `rch_74`, and `rch_114`.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent from Rakuten's dated grid for December 15–20. Same-title record 138 uses a different manifest URL. |
| `rch_74` | 麻雀 | Exact ID absent for December 15–20. Same-title record 139 uses a different manifest URL. |
| `rch_114` | 九州・沖縄　街ネタ | Exact ID absent for December 15–20. Same-title record 141 uses a different manifest URL. |

[Rakuten's dated grid](https://channel.rakuten.co.jp/schedule) contains timed programmes for the same-title records, but their IDs and manifest URLs do not match the confirmed-live streams. No programme data was transferred by name. The three existing exact-ID mappings remain enabled for automatic recovery.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was established for these three exact streams.
- Dead or unpublished channels touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 3,996 programmes across 42 validated live channels, including 3,992 current or future entries. The build checked December 15–19; manual identity review also checked December 20.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: same-title records 138, 139, and 141 cannot be assigned to the live streams without evidence linking their different IDs and manifest URLs.
- Remaining live channels without EPG coverage: `rch_34`, `rch_74`, and `rch_114`.
