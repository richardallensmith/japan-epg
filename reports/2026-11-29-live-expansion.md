# 2026-11-29 nightly live EPG review

The confirmed-live playlist contains 49 channels. Six lacked validated current programme coverage. [Rakuten's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-11-29&platform=WEB) returned status 200 and 57 channel records on each checked date from November 28 through December 2. None of the six exact live `rch_` IDs appeared. Every same-name record used another ID and a different manifest URL, so its schedule cannot be assigned to the live stream. No new mapping was supported.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent; same-name record 138 has another manifest URL. Existing exact-ID mapping remains configured for automatic recovery. |
| `rch_74` | 麻雀 | Exact ID absent; same-name record 139 has another manifest URL. Existing exact-ID mapping remains configured for automatic recovery. |
| `rch_35` | パチンコ・パチスロ | Exact ID absent; same-name record 134 has another manifest URL. Existing exact-ID mapping remains configured for automatic recovery. |
| `rch_86` | ワンニャンチャンネル | Exact ID absent; same-name record 137 has another manifest URL. Existing exact-ID mapping remains configured for automatic recovery. |
| `rch_37` | エンタメ～テレDEEP | Exact ID absent; same-name record 130 has another manifest URL. No validated exact-stream schedule. |
| `rch_100` | 囲碁・将棋ライト (R) | Exact ID absent; same-name record 133 has another manifest URL. Historical exact-ID mapping remains disabled pending valid listings. |

## Validation and changes

- `python3 -m unittest discover -v`: 88 tests passed.
- Required `--days 2` build using `output/japan-live.m3u` for active generation and the full upstream playlist for inventory reconciliation: passed. It produced 3,971 programmes across 43 validated live channels, including 3,953 current/future entries. Latest stop: December 2 at 02:00 JST. Four configured mappings with absent exact-ID source records were omitted from the feed and marked pending for this run.
- Newly covered live channels: none. Remaining live channels without validated EPG coverage: `rch_34`, `rch_74`, `rch_35`, `rch_86`, `rch_37`, `rch_100`.
- Dead or unpublished channel mappings touched: none.
- Files changed: `config/channel_status.json` (current reconciliation, validation, and deferral evidence), `cache/translations.json` (current translation cache), `output/epg.xml` (validated feed), and this report. No mapping, adapter, fixture, test, or override changed.
- Source concern: Rakuten publishes same-name replacement records with different IDs and manifest URLs; exact stream equivalence remains unproven.
