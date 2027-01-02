# 2027-01-02 nightly live EPG review

The confirmed-live playlist contains 42 channels. The two without usable current EPG data, `rch_113` and `rch_114`, were selected and examined. Neither exact stream has a validated current schedule. Their existing mappings remain enabled for automatic recovery; no programme data was assigned from a different stream.

## Live candidates examined and unchanged

- `rch_113` (Pureiba! Games / ぷれいば！): [R Channel's official dated grid](https://backendapi.channel.rakuten.co.jp/platform/content/programs?date=2027-01-02&platform=WEB) omitted ID 113 on every checked date from January 1 through January 6. Similarly named ID 143 has timed programmes but a different manifest URL from the confirmed-live Amagi stream. The [channel's own site](https://play-ba.com/) did not establish a current timed guide for that exact stream.
- `rch_114` (Kyushu and Okinawa Local / 九州・沖縄　街ネタ): The same official grid omitted ID 114 on every checked date from January 1 through January 6. Similarly named ID 141 has timed programmes but a different manifest URL from the confirmed-live Amagi stream. No independent timed guide tied to the exact stream was established.

The production adapter checked January 1–5 and marked both channels pending. They were omitted from XMLTV while their exact-ID configurations remain enabled.

## Other inventory review

The full upstream playlist contains 167 channels. Its unmapped IDs `rch_75`, `rch_85`, and `rch_94` appear in the current official grid, but their guide manifest URLs differ from the upstream stream URLs. IDs 75 and 85 also have different guide titles. No dead or unpublished channel mapping was changed; historical mappings were preserved.

## Validation and changes

- New live EPG coverage: none.
- `python3 -m unittest discover -v`: 92 tests passed.
- Required 48-hour live-playlist build: passed with 3,739 programmes across 40 validated live channels, including 3,734 current or future entries. Every emitted channel has current or future entries. Latest stop: January 5 at 02:01:44 JST.
- Files changed: `config/channel_status.json`, `cache/translations.json`, `output/epg.xml`, `README.md`, and this report. No mapping, adapter, fixture, test, or override changed.
- Source concern: guide IDs 143 and 141 cannot be assigned to live IDs 113 and 114 without evidence that their different streams carry the same schedules.
- Remaining live channels without EPG coverage: `rch_113` and `rch_114`.
