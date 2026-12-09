# 2026-12-09 nightly live EPG review

The confirmed-live playlist contains 47 channels. Four lack current validated programme coverage. [Rakuten's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-09&platform=WEB) returned 57 channel records on each checked day, December 8–12, but omitted all four exact live IDs and stream URLs.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID and stream URL absent; same-name grid record 138 has a different manifest URL. |
| `rch_74` | 麻雀 | Exact ID and stream URL absent; same-name grid record 139 has a different manifest URL. |
| `rch_35` | パチンコ・パチスロ | Exact ID and stream URL absent; same-name grid record 134 has a different manifest URL. |
| `rch_86` | ワンニャンチャンネル | Exact ID and stream URL absent; same-name grid record 137 has a different manifest URL. |

The four existing exact-ID mappings remain enabled. They can resume coverage if their original grid records return with matching stream URLs and current timed listings. No same-name replacement schedule was assigned.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was found for the four exact live streams.
- Dead or unpublished channels touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 4,042 programmes across 43 validated live channels, including 4,030 current or future entries. The four absent-grid streams were omitted from XMLTV and marked pending in the reconciled status file.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: Rakuten's same-name records have different IDs and manifest URLs. Their schedules cannot be safely mapped to the confirmed-live streams.
- Remaining live channels without EPG coverage: `rch_34`, `rch_74`, `rch_35`, and `rch_86`.
