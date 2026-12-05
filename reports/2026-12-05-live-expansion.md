# 2026-12-05 nightly live EPG review

The confirmed-live playlist contains 48 channels. Five lack validated current programme coverage. [Rakuten's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-05&platform=WEB) returned 57 channel records on each checked date from December 4 through December 8, but omitted all five exact live IDs. Same-name records have different IDs and manifest URLs from the confirmed-live streams. Searches for an alternative timed guide tied to the exact Amagi stream URLs found playlist references, not a usable schedule.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent; same-name record 138 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_74` | 麻雀 | Exact ID absent; same-name record 139 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_35` | パチンコ・パチスロ | Exact ID absent; same-name record 134 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_86` | ワンニャンチャンネル | Exact ID absent; same-name record 137 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_37` | エンタメ～テレDEEP | Exact ID absent; same-name record 130 has a different manifest URL. No exact-stream timed guide was established, so no mapping was added. |

## Validation and changes

- New live EPG coverage: none. These five channels remain without usable EPG coverage.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 4,039 programmes across 43 validated live channels; 4,036 entries were current or future. The four configured gaps were omitted from this run's XMLTV and marked pending, while their mappings remain enabled for automatic exact-ID recovery.
- Dead or unpublished channels touched: none. The historical `rch_100` mapping remains intact.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten publishes same-name records with different IDs and stream URLs. There is no evidence that their timed programmes apply to the confirmed-live feeds.
