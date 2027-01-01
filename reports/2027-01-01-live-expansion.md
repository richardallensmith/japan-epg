# 2027-01-01 nightly live EPG review

The confirmed-live playlist contains 43 channels. No new schedule could be tied to the two previously uncovered live streams, `rch_113` and `rch_114`. Fast TV's public player also stopped listing the live `fastch_v2_pett1` identity today, so that feed awaits a current verified guide. Their historical mappings remain enabled for automatic recovery.

## Live candidates examined and unchanged

- `rch_113` (ぷれいば！): Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2027-01-01&platform=WEB) omits exact ID 113 on the dates checked from December 31 through January 4. Similarly named ID 143 has a different manifest URL from the confirmed-live stream.
- `rch_114` (九州・沖縄　街ネタ): The same grid omits exact ID 114. Similarly named ID 141 has a different manifest URL from the confirmed-live stream.
- `fastch_v2_pett1` (Pet TV): The [Fast TV public player channel list](https://fastv.jp/) now has 18 channels and omits exact channel ID `pett1`. Its programme-list endpoint returned HTTP 402, so no current/future programme entries could be validated. The existing mapping remains enabled; the production build now marks an absent player identity pending while still rejecting changed names, duplicate IDs, and different stream URLs.

No alternate schedules were assigned by title alone. The upstream-only Rakuten channels with grid IDs 94, 75, and 85 have guide manifest URLs different from their upstream playlist URLs. No dead or unpublished channel mapping was changed.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 92 tests passed.
- Required 48-hour live-playlist build: passed with 3,663 programmes across 40 validated channels, including 3,652 current or future entries. The three channels above were marked pending and omitted from XMLTV.
- Files changed: `src/fetch/fastv.py`, `src/main.py`, `tests/test_fastv_source.py`, `tests/test_build.py`, `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping, fixture, or translation override changed.
- Remaining live channels without current EPG coverage: `rch_113`, `rch_114`, and `fastch_v2_pett1`.
