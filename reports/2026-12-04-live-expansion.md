# 2026-12-04 nightly live EPG review

The confirmed-live playlist contains 48 channels. Five lack validated current programme coverage. [Rakuten's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-04&platform=WEB) returned 57 channel records on each checked date from December 3 through December 8. None of the five exact live `rch_` IDs appeared. Each same-name record has a different ID and manifest URL from the confirmed-live stream, so the records do not establish schedule equivalence. A search for a timed guide tied to the exact Amagi stream URLs did not establish an alternative source.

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
- Required 48-hour live-playlist build: passed with 4,052 programmes across 43 validated live channels; 4,045 entries were current or future. The four configured gaps were omitted from this run's XMLTV and marked pending, while their mappings remain enabled for automatic exact-ID recovery.
- Dead or unpublished channels touched: none. The historical `rch_100` mapping remains intact.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten publishes same-name records with different IDs and stream URLs. There is no evidence that their timed programmes apply to the confirmed-live feeds.
