# 2026-12-02 nightly live EPG review

The confirmed-live playlist contains 48 channels. Five lacked validated current programme coverage. [Rakuten's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-02&platform=WEB) returned 57 channel records on each checked date from December 1 through December 6. None of the five exact live `rch_` IDs appeared. Each same-name record has a different ID and manifest URL from the confirmed-live stream, so none supports a new or reassigned mapping.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent; same-name record 138 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_74` | 麻雀 | Exact ID absent; same-name record 139 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_35` | パチンコ・パチスロ | Exact ID absent; same-name record 134 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_86` | ワンニャンチャンネル | Exact ID absent; same-name record 137 has a different manifest URL. Enabled historical mapping retained for exact-ID recovery. |
| `rch_37` | エンタメ～テレDEEP | Exact ID absent; same-name record 130 has a different manifest URL. No exact-stream timed guide was established. |

## Validation and changes

- New live EPG coverage: none. The five channels above remain without usable EPG coverage.
- `python3 -m unittest discover -v`: 88 tests passed. A fixture test now retains historical R Channel identity checks when a stream has left the confirmed-live playlist.
- Required 48-hour live-playlist build: passed with 3,978 programmes across 43 validated live channels; 3,963 entries were current or future. The four configured mappings above were omitted from this run's XMLTV and marked pending, while remaining enabled for automatic recovery.
- Dead or unpublished channels touched: none. `rch_100` is absent from the confirmed-live playlist, and its historical disabled mapping was left intact.
- Files changed: `tests/test_rchannel_source.py`, `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten currently publishes replacement-looking records with the same names but different IDs and stream URLs. Their schedule equivalence to the confirmed-live feeds is unproven.
