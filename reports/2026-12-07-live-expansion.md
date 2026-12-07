# 2026-12-07 nightly live EPG review

The confirmed-live playlist has 47 channels. The required 48-hour build validated current or future programmes for 43 of them. Four R Channel streams remain without usable programme coverage. [Rakuten's dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-07&platform=WEB) returned 57 channel records for each checked date from December 6 through December 10, but omitted the four exact live IDs.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent. Same-name grid record 138 has a different manifest URL. |
| `rch_74` | 麻雀 | Exact ID absent. Same-name grid record 139 has a different manifest URL. |
| `rch_35` | パチンコ・パチスロ | Exact ID absent. Same-name grid record 134 has a different manifest URL. |
| `rch_86` | ワンニャンチャンネル | Exact ID absent. Same-name grid record 137 has a different manifest URL. |

All four historical source mappings remain enabled for automatic recovery if their exact IDs reappear with matching stream URLs. No same-name schedule was substituted. These are the remaining confirmed-live channels without EPG coverage.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was found for the four exact live streams.
- Dead or unpublished channels touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 4,046 programmes across 43 validated live channels, including 4,036 current or future entries. The four absent-grid streams were omitted from XMLTV and marked pending in the reconciled status file.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten's same-name replacement records have different IDs and stream URLs. Assigning their schedules to the confirmed-live Amagi streams would be speculative.
