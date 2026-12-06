# 2026-12-06 nightly live EPG review

The confirmed-live playlist contains 47 channels. Four lack validated current programme coverage. [Rakuten's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-06&platform=WEB) returned 57 channel records on each checked date from December 5 through December 9, but omitted all four exact live IDs. The same-name records have different IDs and manifest URLs from the confirmed-live streams. Searches for a timed guide tied to the exact Amagi stream URLs found playlist references, not a usable schedule.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent; same-name grid record 138 uses a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_74` | 麻雀 | Exact ID absent; same-name grid record 139 uses a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_35` | パチンコ・パチスロ | Exact ID absent; same-name grid record 134 uses a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_86` | ワンニャンチャンネル | Exact ID absent; same-name grid record 137 uses a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |

`rch_37` is absent from the confirmed-live playlist in this run. Its upstream inventory record and unmapped status were left intact.

## Validation and changes

- New live EPG coverage: none. The four candidates above remain without usable EPG coverage.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 4,006 programmes across 43 validated live channels; 3,998 entries were current or future. The four absent-grid streams were omitted from this run's XMLTV and marked pending, while their mappings remain enabled for automatic exact-ID recovery.
- Dead or unpublished channels touched: none. The historical `rch_100` mapping remains intact.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten's newer same-name records cannot be assigned to the confirmed-live Amagi streams without evidence that their timed programmes match those exact streams.
