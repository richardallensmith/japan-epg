# 2026-12-25 nightly live EPG review

The confirmed-live playlist contains 43 channels. The 48-hour production build validated current/future programme data for 41. No new live mapping was supported today.

## Live candidates examined and unchanged

The existing exact-ID mappings for `rch_113` (ぷれいば！) and `rch_114` (九州・沖縄　街ネタ) remain enabled for automatic recovery. Rakuten's [official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2026-12-25&platform=WEB) omitted IDs 113 and 114 on every checked date from December 24 through December 29. Same-title records 143 and 141 have timed programmes but publish different manifest URLs from the confirmed-live Amagi streams. Neither replacement schedule was assigned by name alone. Both live channels remain pending until exact-source listings return or a trustworthy guide tied to their streams is established.

## Source adapter repair

Fast TV's current player channel list uses `live2.fastv.jp` for 13 streams whose confirmed-live playlist URLs use `livetv.fastv.jp`. Each alternate URL has the same channel assembly path and its live master manifest matched byte for byte. The guide uses the unresolvable `liv2.fastv.jp` hostname for `fastch_v2_krdrm`; the identical assembly path on `live2.fastv.jp` and `livetv.fastv.jp` served matching valid manifests. The adapter now checks these specific host forms and requires matching live manifest bytes before accepting the guide identity. Programme identity, title, and time validation remain unchanged.

## Other inventory review

The full upstream playlist contains 167 channels. Unmapped, upstream-only Rakuten IDs were checked against the current dated grid. None had a current exact-ID grid row with a matching manifest URL; no dead or unpublished channel mapping was changed. Historical mappings remain in place for automatic recovery.

## Validation and changes

- New live EPG coverage: none; existing coverage restored for the current Fast TV guide host changes.
- `python3 -m unittest discover -v`: 90 tests passed.
- Required 48-hour live-playlist build: passed with 3,973 programmes across 41 validated channels, including 3,960 current or future entries. `rch_113` and `rch_114` were omitted from XMLTV and marked pending in the inventory.
- Files changed: `src/fetch/fastv.py`, `tests/test_fastv_source.py`, `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No channel mapping or translation override changed.
- Source concern: Rakuten's IDs 143 and 141 cannot be assigned to live IDs 113 and 114 without evidence that their different streams carry the same schedules. Fast TV's `liv2` typo relies on comparing its exact path via the working `live2` host; a path or manifest mismatch still rejects it.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
