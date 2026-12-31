# 2026-12-31 nightly live EPG review

The confirmed-live playlist contains 43 channels. I selected the two without current validated EPG coverage, `rch_113` and `rch_114`. Neither could be added without assigning another stream's schedule. Existing mappings remain enabled so they can recover automatically when their exact guide entries return.

## Live candidates examined and unchanged

- `rch_113` (ぷれいば！): The [official R Channel dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-31&platform=WEB) has no ID 113 on any checked date from December 30 through January 3. It lists a similarly named ID 143 with a different manifest URL from the confirmed-live ID 113 stream.
- `rch_114` (九州・沖縄　街ネタ): The same grid has no ID 114 on those dates. Similarly named ID 141 has a different manifest URL from the confirmed-live ID 114 stream.

The matching names do not establish that either alternate guide describes the exact live stream. Both channels remain pending in the inventory and are omitted from the generated XMLTV until their source listings return.

## Other inventory review

The full upstream playlist contains 167 channels. The current official grid lists unmapped upstream IDs `rch_75`, `rch_94`, and `rch_85`, but all three guide manifest URLs differ from their upstream playlist URLs. IDs 75 and 85 also have different guide titles. No dead or unpublished channel mapping was changed, and historical mappings remain intact.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 3,749 programmes across 41 validated channels, including 3,735 current or future entries. `rch_113` and `rch_114` were marked pending.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, source adapter, fixture, test, or override changed.
- Source concern: guide IDs 141 and 143 cannot be substituted for live IDs 114 and 113 without exact stream schedule evidence.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
