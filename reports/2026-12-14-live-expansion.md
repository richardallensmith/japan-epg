# 2026-12-14 nightly live EPG review

The confirmed-live playlist contains 45 channels. The two without current validated programme coverage remain `rch_34` and `rch_74`. [Rakuten's official dated grid](https://channel.rakuten.co.jp/schedule) omitted both exact IDs on every checked date, December 13–17. Both confirmed-live Amagi streams returned HTTP 200, so stream availability does not resolve the missing schedule identity.

## Live candidates examined and unchanged

| Live `tvg-id` | Channel | Finding |
|---|---|---|
| `rch_34` | ムビドラTV | Exact ID absent; same-title grid record 138 has current programmes but a different manifest URL from the live stream. |
| `rch_74` | 麻雀 | Exact ID absent; same-title grid record 139 has current programmes but a different manifest URL from the live stream. |

The existing exact-ID mappings remain enabled for automatic recovery if Rakuten restores matching rows with current timed listings. No schedule was transferred from the same-title records. No public timed guide was established for either exact live stream.

## Validation and changes

- New live EPG coverage: none; no trustworthy current guide was found for the two exact live streams.
- Dead or unpublished channels touched: none; historical mappings remain intact.
- `python3 -m unittest discover -v`: 88 tests passed.
- Required 48-hour live-playlist build: passed with 4,082 programmes across 43 validated live channels, including 4,068 current or future entries. The two absent-grid streams were omitted from XMLTV and marked pending in the reconciled status file.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report.
- Source concern: records 138 and 139 use different IDs and manifest URLs; matching names do not prove that their programmes describe the confirmed-live streams.
- Remaining live channels without EPG coverage: `rch_34` and `rch_74`.
