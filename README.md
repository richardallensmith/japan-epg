# Japan EPG

An English-first XMLTV generator for Japanese IPTV players. It has configured mappings for Tokyo, Kansai, BS, CS, conventional specialty, and FAST services; the active feed includes only channels in the confirmed-live playlist. Japanese-language sources retain their original metadata alongside translated English metadata; English-only sources retain their original English metadata.

The playlist remains the authority for channel identity. The generator refuses to write a feed if any live playlist ID differs from its configured, reviewed value.

## Current channels

| Playlist name | Exact `tvg-id` | Schedule service |
|---|---|---|
| NHK G | `NHK東京・総合_jp` | NHK Tokyo area `130`, service `g1` |
| NHK E | `NHK東京・教育_jp` | NHK Tokyo area `130`, service `e1` |
| NHK BS | `NHK・BS_jp` | NHK Tokyo area `130`, service `s1` |
| NTV | `日本テレビ_jp` | G.GUIDE Tokyo, station `日テレ1` |
| TV Asahi | `テレビ朝日_jp` | G.GUIDE Tokyo, station `テレビ朝日` |
| TBS | `TBS_jp` | G.GUIDE Tokyo, station `TBS1` |
| TV Tokyo | `テレ東_jp` | G.GUIDE Tokyo, station `テレ東` |
| Fuji TV | `フジテレビ_jp` | G.GUIDE Tokyo, station `フジテレビ` |
| TOKYO MX1 | `TOKYO・MX_jp` | G.GUIDE Tokyo, guarded line 8 |
| TOKYO MX2 (HD 720p) | `TOKYO・MX2_jp` | G.GUIDE Tokyo, guarded line 9 |
| BS NTV | `BS日テレ_jp` | G.GUIDE BS, station `BS日テレ` |
| BS Asahi | `BS朝日_jp` | G.GUIDE BS, station `BS朝日1` |
| BS TBS | `BS-TBS_jp` | G.GUIDE BS, station `BS-TBS` |
| BS TV Tokyo | `BSテレ東_jp` | G.GUIDE BS, station `ＢＳテレ東` |
| BS Fuji | `BSフジ_jp` | G.GUIDE BS, station `BSフジ・181` |
| BS11 | `BS11-イレブン_jp` | G.GUIDE BS, guarded line 12 |
| BS 12 | `BS12トゥエルビ_jp` | G.GUIDE BS, guarded line 13 |
| NHK G Osaka | `NHK大阪・総合_jp` | NHK Osaka area `270`, service `g1` |
| NHK E Osaka | `NHK大阪・教育_jp` | NHK Osaka area `270`, service `e1` |
| MBS | `毎日テレビ_jp` | G.GUIDE Osaka, station `MBS` |
| ABC | `ABCテレビ_jp` | G.GUIDE Osaka, station `ABCテレビ1` |
| TV Osaka | `テレビ大阪_jp` | G.GUIDE Osaka, station `テレビ大阪1` |
| Kansai TV | `関西テレビ_jp` | G.GUIDE Osaka, station `関西テレビ1` |
| ytv | `読売テレビ_jp` | G.GUIDE Osaka, station `読売テレビ1` |
| SUN | `サンテレビ_jp` | G.GUIDE Osaka, station `サンテレビ1` |
| KBS | `KBS京都_jp` | G.GUIDE Osaka, station `KBS京都` |
| BS 10 | `BS10_jp` | G.GUIDE BS, service `200` |
| JCOM BS | `J-COM-BS_jp` | G.GUIDE BS, service `260` |
| BS Yoshimoto | `BSよしもと_jp` | G.GUIDE BS, service `265` |
| WOWOW Prime | `CH.621` | G.GUIDE BS, service `191` |
| WOWOW Live | `CH.622` | G.GUIDE BS, service `192` |
| WOWOW Cinema | `CH.623` | G.GUIDE BS, service `193` |
| BS 10 Premium | `CH.625` | G.GUIDE BS, service `201` |
| WOWOW Plus | `CH.630` | G.GUIDE BS, service `252` |
| Fishing Vision | `rch_46` | G.GUIDE BS, service `251` |
| Green Channel | `CH.688` | G.GUIDE BS, service `234` |
| JSport 1 | `CH.603` | G.GUIDE BS, service `242` |
| JSport 2 | `CH.604` | G.GUIDE BS, service `243` |
| JSport 3 | `CH.606` | G.GUIDE BS, service `244` |
| JSport 4 | `CH.605` | G.GUIDE BS, service `245` |
| Toei Channel | `CH.629` | G.GUIDE CS, service `218` |
| Eisei Gekijo | `CH.628` | G.GUIDE CS, service `219` |
| Neco Channel | `rch_59` | G.GUIDE CS, service `223` |
| The Cinema | `CH.631` | G.GUIDE CS, service `227` |
| Movie Plus | `CH.632` | G.GUIDE CS, service `240` |
| Jidaigeki Senmon | `CH.662` | G.GUIDE CS, service `292` |
| Family Gekijyo | `CH.660` | G.GUIDE CS, service `293` |
| Home Drama Channel | `CH.661` | G.GUIDE CS, service `294` |
| TBS Channel 1 | `CH.616` | G.GUIDE CS, service `296` |
| TBS Channel 2 | `CH.617` | G.GUIDE CS, service `297` |
| TV Asahi Channel 1 | `CH.611` | G.GUIDE CS, service `298` |
| TV Asahi Channel 2 | `CH.612` | G.GUIDE CS, service `299` |
| Nittele Plus | `CH.619` | G.GUIDE CS, service `300` |
| Channel Ginga | `CH.664` | G.GUIDE CS, service `305` |
| Fuji TV ONE | `CH.614` | G.GUIDE CS, service `307` |
| Fuji TV TWO | `CH.615` | G.GUIDE CS, service `308` |
| Fuji TV NEXT | `CH.613` | G.GUIDE CS, service `309` |
| QVC (CS) | `CH.525` | G.GUIDE CS, service `161` |
| Shop Channel | `ショップチャンネル_jp` | G.GUIDE CS, service `55` |
| NHK World-Japan | `NHKWorldJapan.jp` | NHK WORLD-JAPAN English live TV timetable |
| Weather News | `rch_45` | Weathernews LiVE official rolling timetable |
| GSTV (CS) | `CH.527` | SKY PerfecTV premium CS527 guide |
| 日テレNEWS | `rch_47` | R Channel official dated grid, channel 47 |
| FNNプライムオンライン | `rch_108` | R Channel official dated grid, channel 108 |
| MBSニュース | `rch_115` | R Channel official dated grid, channel 115 |
| 日テレNEWSセレクト | `rch_101` | R Channel official dated grid, channel 101 |
| 共同通信News | `rch_56` | R Channel official dated grid, channel 56 |
| NewsWorld | `rch_103` | R Channel official dated grid, channel 103 |
| オリコンニュース | `rch_54` | R Channel official dated grid, channel 54 |
| Euronews | `rch_90` | R Channel official dated grid, channel 90 |
| Reuters 60 | `rch_120` | R Channel official dated grid, channel 120 |
| NTV Pro Wrestling | `rch_97` | R Channel official dated grid, channel 97 |
| ムビドラTV | `rch_34` | R Channel official dated grid, channel 34 |
| 手塚プロダクションTV | `rch_73` | R Channel official dated grid, channel 73 |
| ビジネス・プレミアム (FAST) | `fastch_v2_busns` | Fast TV public player guide, channel `busns` |
| エンタメニュース (FAST) | `fastch_v2_entns` | Fast TV public player guide, channel `entns` |
| GOLF LIFE (FAST) | `fastch_v2_bgolf` | Fast TV public player guide, channel `bgolf` |
| 時代劇TV (FAST) | `fastch_v2_samri` | Fast TV public player guide, channel `samri` |
| LeminoTV (FAST) | `fastch_v2_comdy` | Fast TV public player guide, channel `comdy` |
| エンタメ・アジア (FAST) | `fastch_v2_asdrm` | Fast TV public player guide, channel `asdrm` |
| アニマックス FREE (FAST) | `fastch_v2_kids` | Fast TV public player guide, channel `kids` |
| ペットTV (FAST) | `fastch_v2_pett1` | Fast TV public player guide, channel `pett1` |
| キャンプ・アウトドア (FAST) | `fastch_v2_camng` | Fast TV public player guide, channel `camng` |
| 今日のごはんなに? (FAST) | `fastch_v2_travl` | Fast TV public player guide, channel `travl` |
| 観るたび (FAST) | `fastch_v2_recip` | Fast TV public player guide, channel `recip` |
| 丸ごと九州 (FAST) | `fastch_v2_news1` | Fast TV public player guide, channel `news1` |
| ぴあ落語ざんまい (FAST) | `fastch_v2_jpthp` | Fast TV public player guide, channel `jpthp` |
| FASHIONPLUS (FAST) | `fastch_v2_snyon` | Fast TV public player guide, channel `snyon` |
| 囲碁・将棋ライト (FAST) | `fastch_v2_goshogi` | Fast TV public player guide, channel `goshogi` |
| 丸ごと北海道 (FAST) | `fastch_v2_hokkaido` | Fast TV public player guide, channel `hokkaido` |
| 東海ロキポ (FAST) | `fastch_v2_tokai` | Fast TV public player guide, channel `tokai` |
| 韓流チャンネル (FAST) | `fastch_v2_krdrm` | Fast TV public player guide, channel `krdrm` |

Playlist: <https://skinred78.github.io/jp-iptv-epg/jp-playlist.m3u>

Domestic NHK listings come from NHK's official public timetable JSON, the same `api.nhk.jp/r8` endpoint used by <https://www.nhk.jp/timetable/>. NHK WORLD-JAPAN uses its [English live TV timetable](https://masterpl.hls.nhkworld.jp/epg/w/20261025.json). Commercial listings come from G.GUIDE's broadcaster-supplied [terrestrial](https://bangumi.org/epg/td), [BS](https://bangumi.org/epg/bs), and [CS](https://bangumi.org/epg/cs) schedules, using separate Tokyo and Osaka lineups. Each adapter is isolated under `src/fetch/`, so a source can be replaced without changing playlist matching, normalization, translation, XML generation, or validation.

Weather News uses [Weathernews LiVE's own rolling timetable](https://weathernews.jp/wnl/timetable.html), which usually exposes about a day of upcoming entries. GSTV (CS) uses [SKY PerfecTV's dated premium CS527 guide](https://www.skyperfectv.co.jp/program/schedule/premium/channel%3A527/). The Rakuten GSTV and QVC feeds and the Rakuten Igo/Shogi Light feed remain separate identities; the CS and standard channel guides are not reused for them without evidence of matching schedules.

The 2026-10-27 live batch adds 12 more R Channel services: that’s 70s, that’s 80s, that’s 90s00s, that’s Rock, 麻雀, パチンコ・パチスロ, ぷれいば！, ワンニャンチャンネル, 九州・沖縄　街ネタ, QVC, GSTV, and 囲碁・将棋ライト (R). Each uses its own dated grid channel ID, source title, and exact live stream URL. The R Channel QVC, GSTV, and Igo/Shogi Light feeds remain separate from their conventional CS or FAST counterparts. The confirmed-live playlist can show English display names while retaining the upstream `tvg-name`; generation accepts that pinned identity with the same `tvg-id`, and explicit aliases cover the two differently labeled CS shopping feeds. Historical upstream mappings remain enabled for recovered streams.

The R Channel mappings use [R Channel's dated programme grid](https://channel.rakuten.co.jp/schedule). Its JSON rows include channel IDs, titles, stream URLs, and programme start/end times. The adapter checks the exact source channel ID and stream URL against each live playlist entry before using listings. English-only news services retain their source English text without a false Japanese language tag. The grid is a platform endpoint and may change; missing or changed data fails validation rather than substituting a different channel's guide.

The 2026-11-05 live batch adds 12 FAST feeds using [Fast TV's public embedded player](https://fastv.jp/). Its player calls a programme guide API with timed entries and a channel list with stream URLs. Each mapping pins the source channel ID and name, then checks that its stream URL equals the exact live playlist URL. The source's empty-programme placeholders are excluded. The player API may change; identity or schedule failure stops feed generation.

The 2026-11-06 live batch adds the six remaining Fast TV feeds after their public player guide began returning current timed entries. Each source channel ID, source name, and stream URL was checked independently against the confirmed-live playlist. Six other confirmed-live R Channel feeds remain pending because Rakuten's dated grid omitted their exact identities on November 6 and 7; the separate Rakuten Igo/Shogi Light feed is one of them.

On 2026-11-10, five live R Channel feeds remain pending: キッズ (`rch_65`), エンタメ～テレDEEP (`rch_37`), セクシーエンタメチャンネル (`rch_98`), 刺激ストロング (`rch_40`), and 囲碁・将棋ライト (R) (`rch_100`). Rakuten's dated grid for November 9–13 omitted those exact IDs; its same-name records had different IDs and stream URLs. No schedule was assigned by name alone. The 48-hour live build validated 47 mapped channels and 4,280 programmes. Fast TV's LeminoTV guide returned exact duplicate rows, so the adapter now removes identical copies while still rejecting conflicting overlaps.

On 2026-11-15, all six live gaps were checked against Rakuten's official dated grid for November 14–19: キッズ (`rch_65`), エンタメ～テレDEEP (`rch_37`), セクシーエンタメチャンネル (`rch_98`), 刺激ストロング (`rch_40`), 映画（年齢制限あり） (`rch_42`), and 囲碁・将棋ライト (R) (`rch_100`). None of those exact IDs appeared. The guide listed similarly named services under IDs 128, 130, 125, 123, 122, and 133 respectively, but each has a different stream URL. No mapping was added without evidence that those schedules describe the confirmed-live streams. The existing `rch_100` configuration remains disabled until its exact schedule can be validated. The 48-hour live build validated 47 mapped channels and 4,403 programmes.

On 2026-11-19, the confirmed-live playlist has four uncovered channels: キッズ (`rch_65`), エンタメ～テレDEEP (`rch_37`), 映画（年齢制限あり） (`rch_42`), and 囲碁・将棋ライト (R) (`rch_100`). Rakuten's official dated grid for November 18–22 still omits all four exact IDs. It lists similarly named records under IDs 128, 130, 122, and 133, but each has a different manifest URL from the corresponding confirmed-live stream. These four remain pending until a current timed guide can be tied to each exact stream; the historical `rch_100` mapping remains disabled.

The grid also stopped listing two previously mapped live feeds, パチンコ・パチスロ (`rch_35`) and ワンニャンチャンネル (`rch_86`), on every checked date. When an exact R Channel ID is absent throughout the requested grid window, generation marks it pending and omits it from that run's XMLTV. Its source mapping stays enabled so listings resume automatically if the exact ID returns. A partial date gap, changed title or stream URL, and malformed schedule remain fatal errors.

The November 19 48-hour live build validated 45 channels and 4,120 programmes. Six confirmed-live feeds remain without current schedule coverage: the four longstanding gaps above plus `rch_35` and `rch_86`.

On 2026-11-28, the six confirmed-live gaps are ムビドラTV (`rch_34`), 麻雀 (`rch_74`), パチンコ・パチスロ (`rch_35`), ワンニャンチャンネル (`rch_86`), エンタメ～テレDEEP (`rch_37`), and 囲碁・将棋ライト (R) (`rch_100`). Rakuten's official dated grid for November 27–December 1 omits all six exact IDs. It lists same-title channels under IDs 138, 139, 134, 137, 130, and 133, respectively, but each uses a different stream URL from the confirmed-live playlist. The four enabled historical mappings remain enabled for automatic recovery; `rch_100` remains disabled, and `rch_37` remains unmapped. No replacement mapping was made by title alone. Fast TV's current `kids` guide also contains adjacent entries with one-second overlaps; the adapter trims only that shared second while rejecting larger conflicts. The 48-hour live build validated 43 channels and 4,043 programmes.

On 2026-11-30, the same six confirmed-live gaps were checked against Rakuten's official dated grid for November 29–December 4. None of their exact IDs appeared. The same-title records remain IDs 138, 139, 134, 137, 130, and 133, each with a manifest URL different from the corresponding confirmed-live stream. No source evidence ties those programmes to the live streams, so no mapping was added or reassigned. The four enabled historical mappings remain available for automatic recovery; `rch_100` remains disabled and `rch_37` remains unmapped. The 48-hour live-playlist build validated 43 channels and 3,995 programmes; these six remain without current schedule coverage.

On 2026-12-01, the same six confirmed-live R Channel feeds were checked against Rakuten’s official dated grid for November 30–December 5. The exact IDs `rch_34`, `rch_74`, `rch_35`, `rch_86`, `rch_37`, and `rch_100` were absent on every checked date. Same-title records under IDs 138, 139, 134, 137, 130, and 133 respectively still use different manifest URLs, so their programmes cannot be assigned to the confirmed-live streams. The four enabled historical mappings remain available for exact-ID recovery; `rch_100` remains disabled and `rch_37` unmapped. The 48-hour live-playlist build validated 43 channels and 3,972 programmes. These six remain without current schedule coverage.

On 2026-12-02, the confirmed-live playlist contains 48 channels; `rch_100` is no longer live, and its historical mapping remains intact. The five live gaps are `rch_34`, `rch_74`, `rch_35`, `rch_86`, and `rch_37`. Rakuten's official dated grid omitted all five exact IDs on December 1–6. Same-name records under IDs 138, 139, 134, 137, and 130 still use different manifest URLs. No schedule was assigned by name alone. The four enabled historical mappings remain available for exact-ID recovery, while `rch_37` remains unmapped. The 48-hour live build validated 43 channels and 3,978 programmes. See the [nightly review](reports/2026-12-02-live-expansion.md).

On 2026-12-03, the confirmed-live playlist still contains 48 channels. Rakuten's official dated grid omitted the same five exact live IDs on December 2–6. Same-name records still have different IDs and manifest URLs, so their timed programmes cannot be assigned to those streams. The four historical mappings remain enabled for exact-ID recovery; `rch_37` remains unmapped. The 48-hour live build validated 43 channels and 4,006 programmes. See the [nightly review](reports/2026-12-03-live-expansion.md).

On 2026-12-06, the confirmed-live playlist contains 47 channels. `rch_37` is no longer live and remains unmapped. The four live gaps are `rch_34`, `rch_74`, `rch_35`, and `rch_86`. Rakuten's dated grid omitted all four exact IDs on December 5–9. Same-name records under IDs 138, 139, 134, and 137 have different manifest URLs, so their schedules were not assigned to the confirmed-live streams. Their enabled historical mappings remain available for exact-ID recovery. The 48-hour live build validated 43 channels and 4,006 programmes. See the [nightly review](reports/2026-12-06-live-expansion.md).

On 2026-12-07, the confirmed-live playlist still contains 47 channels. Rakuten's dated grid omitted the same four exact live IDs on December 6–10. Same-name records under IDs 138, 139, 134, and 137 still have different manifest URLs. The enabled historical mappings remain available for exact-ID recovery; no guide was assigned by name alone. The 48-hour live build validated 43 channels and 4,046 programmes. See the [nightly review](reports/2026-12-07-live-expansion.md).

On 2026-12-08, the confirmed-live playlist still contains 47 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, `rch_35`, and `rch_86` on December 7–11. Same-name records under IDs 138, 139, 134, and 137 use different manifest URLs, so their schedules were not assigned to the live streams. The four exact-ID mappings remain enabled for automatic recovery. The 48-hour live build validated 43 channels and 4,014 programmes. See the [nightly review](reports/2026-12-08-live-expansion.md).

On 2026-12-09, the confirmed-live playlist still contains 47 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, `rch_35`, and `rch_86` on December 8–12. Same-name records under IDs 138, 139, 134, and 137 still have different manifest URLs from the confirmed-live streams. The four existing mappings remain enabled for exact-ID recovery; no schedule was assigned by name alone. The 48-hour live build validated 43 channels and 4,042 programmes. See the [nightly review](reports/2026-12-09-live-expansion.md).

On 2026-12-10, the confirmed-live playlist still contains 47 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, `rch_35`, and `rch_86` on December 9–13. Same-name records under IDs 138, 139, 134, and 137 have different manifest URLs, so their programmes were not assigned to the live streams. The four existing mappings remain enabled for exact-ID recovery. The 48-hour live build validated 43 channels and 4,029 programmes. See the [nightly review](reports/2026-12-10-live-expansion.md).

On 2026-12-11, the confirmed-live playlist contains 47 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, `rch_35`, and `rch_86` on December 10–14. Same-name records under IDs 138, 139, 134, and 137 still have different manifest URLs from the confirmed-live streams. Their exact-ID mappings remain enabled for recovery. The 48-hour live build validated 43 channels and 3,986 programmes. See the [nightly review](reports/2026-12-11-live-expansion.md).

On 2026-12-12, the confirmed-live playlist contains 45 channels. The two remaining live gaps, `rch_34` and `rch_74`, are absent from Rakuten's dated grid for December 11–15. Same-title records 138 and 139 still use different manifest URLs, so their schedules were not assigned to these live streams. Both exact-ID mappings remain enabled for recovery; historical mappings for channels no longer live were preserved. The 48-hour live build validated 43 channels and 3,977 programmes. See the [nightly review](reports/2026-12-12-live-expansion.md).

On 2026-12-13, the confirmed-live playlist still contains 45 channels. Rakuten's dated grid omitted the two exact live IDs, `rch_34` and `rch_74`, on December 12–16. Same-title records 138 and 139 continued to use different manifest URLs, so neither schedule was assigned to the live streams. Their historical exact-ID mappings remain enabled for recovery. The 48-hour live build validated 43 channels and 4,000 programmes. See the [nightly review](reports/2026-12-13-live-expansion.md).

On 2026-12-14, the confirmed-live playlist contains 45 channels. Rakuten's dated grid omitted the two exact live IDs, `rch_34` and `rch_74`, on December 13–17. Same-title records 138 and 139 still have different manifest URLs, so their programmes were not assigned to the live streams. Both historical exact-ID mappings remain enabled for recovery. The 48-hour live build validated 43 channels and 4,082 programmes. See the [nightly review](reports/2026-12-14-live-expansion.md).

On 2026-12-15, the confirmed-live playlist still contains 45 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, and newly absent `rch_114` on December 14–19. Same-title records 138, 139, and 141 have different manifest URLs from those live streams, so their programmes were not reassigned. All three exact-ID mappings remain enabled for recovery. The 48-hour live build validated 42 channels and 3,998 programmes. See the [nightly review](reports/2026-12-15-live-expansion.md).

On 2026-12-16, the confirmed-live playlist still contains 45 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, and `rch_114` on December 15–20. Same-title records 138, 139, and 141 still use different manifest URLs, so their programmes were not assigned to the live streams. Their exact-ID mappings remain enabled for recovery. The 48-hour live build validated 42 channels and 3,996 programmes. See the [nightly review](reports/2026-12-16-live-expansion.md).

On 2026-12-17, the confirmed-live playlist still contains 45 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, and `rch_114` on December 16–21. Same-title records 138, 139, and 141 continue to use different manifest URLs, so their programmes were not assigned to the live streams. Their exact-ID mappings remain enabled for recovery. The 48-hour live build validated 42 channels and 3,987 programmes. See the [nightly review](reports/2026-12-17-live-expansion.md).

On 2026-12-18, the confirmed-live playlist still contains 45 channels. Rakuten's dated grid omitted `rch_34`, `rch_74`, and `rch_114` on December 17–22. Same-title records 138, 139, and 141 still use different manifest URLs, so their programmes were not assigned to the live streams. Their exact-ID mappings remain enabled for recovery. The 48-hour live build validated 42 channels and 3,976 programmes. See the [nightly review](reports/2026-12-18-live-expansion.md).

On 2026-12-19, the confirmed-live playlist contains 43 channels. The sole live gap is `rch_114`: Rakuten's dated grid omits that exact ID on December 18–23, while same-title record 141 points to a different manifest URL. Its historical mapping remains enabled for recovery. After deferring that gap, two channels present only in the full upstream playlist, TOP BARÇA (`rch_89`) and FUEL TV (`rch_64`), were mapped using their exact official grid IDs and matching stream URLs. See the [nightly review](reports/2026-12-19-live-expansion.md).

On 2026-12-20, the confirmed-live playlist still contains 43 channels. The sole live gap remains `rch_114`: Rakuten's dated grid omits the exact ID on December 19–24, and same-title record 141 has a different stream URL. Its existing mapping remains enabled for automatic recovery. The 48-hour live build validated 42 channels and 3,958 programmes. See the [nightly review](reports/2026-12-20-live-expansion.md).

On 2026-12-21, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live ID `rch_114` on December 20–24; same-title ID 141 uses a different stream URL. Its existing mapping remains enabled for recovery. Fast TV's `samri` guide now lists a second CDN hostname for the same channel assembly path; the adapter confirms that both live HLS manifests match before accepting that specific alias. The 48-hour live build validated 42 channels and 3,920 programmes. See the [nightly review](reports/2026-12-21-live-expansion.md).

On 2026-12-22, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 21–25. Same-title IDs 143 and 141 have different stream URLs, so their schedules were not assigned to the live streams. Both exact-ID mappings remain enabled for recovery. The 48-hour live build validated 41 channels and 3,975 programmes. See the [nightly review](reports/2026-12-22-live-expansion.md).

On 2026-12-23, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 22–26. Same-title IDs 143 and 141 still use different stream URLs, so both exact-ID mappings remain pending for current EPG while enabled for automatic recovery. The 48-hour live build validated 41 channels and 3,969 programmes. See the [nightly review](reports/2026-12-23-live-expansion.md).

On 2026-12-24, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 23–27. Same-title IDs 143 and 141 continue to use different stream URLs, so both exact-ID mappings remain pending for current EPG while enabled for automatic recovery. The 48-hour live build validated 41 channels and 3,978 programmes. See the [nightly review](reports/2026-12-24-live-expansion.md).

On 2026-12-25, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 24–29; same-title IDs 143 and 141 still use different stream URLs. Their mappings remain enabled for automatic recovery. Fast TV's player guide now uses alternate CDN hostnames for several live channels; the adapter accepts only the same assembly path with a matching live manifest, including a verified correction for the guide's `liv2.fastv.jp` hostname typo. The 48-hour live build validated 41 channels and 3,973 programmes. See the [nightly review](reports/2026-12-25-live-expansion.md).

On 2026-12-26, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 25–30; same-title IDs 143 and 141 still use different stream URLs. Both exact-ID mappings remain enabled for automatic recovery and pending for current EPG. The 48-hour live build validated 41 channels and 4,040 programmes. See the [nightly review](reports/2026-12-26-live-expansion.md).

On 2026-12-27, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 26–31; same-title IDs 143 and 141 still use different stream URLs. Their exact-ID mappings remain enabled for recovery and pending for current EPG. The 48-hour live build validated 41 channels and 4,097 programmes. See the [nightly review](reports/2026-12-27-live-expansion.md).

On 2026-12-28, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 27–January 1; same-title IDs 143 and 141 use different stream URLs. Their mappings remain enabled for recovery and pending for current EPG. The 48-hour live build validated 41 channels and 4,015 programmes. See the [nightly review](reports/2026-12-28-live-expansion.md).

On 2026-12-29, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 28–January 2; same-title IDs 143 and 141 use different stream URLs. Their mappings remain enabled for recovery and pending for current EPG. The 48-hour live build validated 41 channels and 3,999 programmes. See the [nightly review](reports/2026-12-29-live-expansion.md).

On 2026-12-30, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 29–January 2; same-title IDs 143 and 141 use different stream URLs. Both mappings remain enabled for recovery and pending for current EPG. The 48-hour live build validated 41 channels and 3,905 programmes. See the [nightly review](reports/2026-12-30-live-expansion.md).

On 2026-12-31, the confirmed-live playlist still contains 43 channels. Rakuten's dated grid omitted exact live IDs `rch_113` and `rch_114` on December 30–January 3; similarly named IDs 143 and 141 have different stream URLs. The existing exact-ID mappings remain enabled for recovery and pending for current EPG. The 48-hour live build validated 41 channels and 3,749 programmes. See the [nightly review](reports/2026-12-31-live-expansion.md).

On 2027-01-01, the confirmed-live playlist contains 43 channels. Rakuten's dated grid still omits exact live IDs `rch_113` and `rch_114`, while similarly named IDs 143 and 141 use different stream URLs. Fast TV's public player list now omits exact live ID `fastch_v2_pett1`; the adapter marks an absent player identity pending for this build while retaining its enabled historical mapping for recovery. The 48-hour live build validated 40 channels and 3,663 programmes. See the [nightly review](reports/2027-01-01-live-expansion.md).

On 2027-01-02, the confirmed-live playlist contains 42 channels. Rakuten's dated grid omits exact live IDs `rch_113` and `rch_114` on January 1–6; similarly named IDs 143 and 141 still use different stream URLs. Both exact-ID mappings remain enabled for recovery and pending for current EPG. The 48-hour live build validated 40 channels and 3,739 programmes. See the [nightly review](reports/2027-01-02-live-expansion.md).

## Generate and validate

Python 3.11 or newer is required. There are no third-party runtime dependencies.

```bash
python3 -m unittest discover -v
python3 -m src.main
```

The second command downloads the current playlist and official schedule, translates cache misses, validates the complete result, then writes `output/epg.xml` atomically. A failed fetch, empty schedule, ID mismatch, or validation failure exits nonzero. Translation provider failures retain source text so current listings remain publishable. It never substitutes fixture or sample programmes.

Useful options:

```bash
python3 -m src.main --days 1 --description-chars 48 --output output/epg.xml
```

Build only selected configured channels by repeating `--channel`:

```bash
python3 -m src.main --channel nhk_g_tokyo --channel nhk_e_tokyo
```

NHK broadcast days cross midnight, so the source adapter fetches the overlapping previous/current/next broadcast dates and then retains only current/upcoming entries in the requested window.

## Translation policy

Translation is layered in this order:

1. Manual exact overrides in `config/translation_overrides.yaml`.
2. Established recurring-title mappings in `config/title_overrides.yaml`.
3. Deterministic rules for recurring structures such as Grand Sumo basho/day labels, serial drama digests, regional news, episode numbers, and special/finale markers.
4. Cached machine translation for variable subtitles, uncatalogued titles, genres, and concise description summaries.

The full Japanese title and full Japanese description from NHK are always retained. The English description is intentionally a concise translated summary (48 Japanese characters by default) to keep the no-key first-run translation volume reasonable. Increase `--description-chars` when using a higher-quota setup.

The fallback layer is a replaceable provider chain using Google Translate's public endpoint and MyMemory. Results are stored in `cache/translations.json`, making future refreshes stable and reducing external requests. The workflow sends no contact email by default; the owner can deliberately configure a `MYMEMORY_EMAIL` repository secret for MyMemory's documented higher quota. Text sent for a cache miss is shared with the provider; replace the providers or pre-fill manual overrides if that is undesirable.

Do not silently map a mistranslated proper name in code. Add a reviewed title/description override so future rebuilds remain deterministic.

## XMLTV compatibility and validation

The output uses timezone-aware XMLTV timestamps such as `20260926190000 +0900`. They remain in Japan time; TiviMate and Sparkle convert them for display.

Validation fails on:

- a missing or mismatched playlist channel ID;
- zero programme entries or zero current/future entries for any configured channel;
- malformed timestamps or a stop time not after its start;
- duplicate channels or programmes;
- programmes assigned to another channel;
- missing bilingual titles;
- a feed whose last programme is suspiciously near/past the current time;
- non-Japan offsets, conflicting overlaps, fewer than three entries, placeholder-only schedules, or listings starting more than six hours ahead.

Japanese and English titles are emitted when the source provides Japanese and translation is available. English-only source entries carry English titles and descriptions without a misleading Japanese language tag. XML is built with the standard library XML writer, which escapes titles and descriptions safely.

## Structure

```text
config/                 channel and translation policy
src/fetch/              replaceable schedule adapters
src/playlist.py         M3U parsing and identity matching
src/normalize.py        ordering and duplicate prevention
src/translate.py        mappings, rules, MT, and cache
src/xmltv.py            XMLTV serialization
src/validate.py         fail-closed feed checks
src/main.py             end-to-end command
cache/translations.json stable translation cache
output/epg.xml          generated feed
tests/                  offline unit tests
.github/workflows/      prepared six-hour refresh workflow
```

## Published GitHub Pages feed

The player-ready feed is published at:

```text
https://richardallensmith.github.io/japan-epg/epg.xml
```

Repository: <https://github.com/richardallensmith/japan-epg>

`.github/workflows/update-epg.yml` runs tests, fetches current listings, validates the XML, and republishes the feed every six hours. GitHub Pages uses enforced HTTPS. The deploy job remains gated by the repository variable below so publication can be paused without deleting the workflow:

```text
ENABLE_PAGES_PUBLISH=true
```

Use the published `epg.xml` URL directly as an EPG source in TiviMate or Sparkle.

## Further expansion

Add channel records under `config/channels.yaml`, then implement or reuse a schedule adapter under `src/fetch/`. Keep each playlist ID pinned and covered by an offline fixture test before enabling the channel.

FAST channels are intentionally deferred until the major terrestrial, BS, and conventional specialty services are complete.

The 2026-10-25 live batch adds QVC's distinct CS161 feed, Shop Channel's CS055 feed, and NHK WORLD-JAPAN's English service. The QVC and Shop Channel mappings guard both the G.GUIDE line position and service ID. [SKY PerfecTV](https://www.skyperfectv.co.jp/program/schedule/basic/channel%3ACS161/) identifies QVC as CS161; [Shop Channel](https://www.shopch.jp/sp/CommonViewTypeDInit.do?incPath=%2Finfo%2Ftvhelp_bs.html) identifies its own service as CS055. NHK WORLD-JAPAN's timetable is kept separate from domestic NHK schedules. The similarly named Rakuten QVC feed is not mapped by equivalence.


## Channel-status inventory

`config/channel_status.json` accounts for every exact name/ID pair in the live playlist. Each build reconciles the entire playlist before fetching schedules, including newly added entries and identities removed since the previous build. Removed entries remain in the inventory with `present: false` and do not count toward live totals. Stream URLs are not stored.

Statuses are `pending`, `enabled`, `grouped`, or `blocked`. Configuration alone never marks a channel enabled: only a successful current feed validation records its programme count, coverage, source options, and validation time. `grouped` and `blocked` require a documented reason and source evidence. Newly discovered or changed identities start pending. Separate Rakuten and FAST feeds require their own current schedules and exact identity checks; conventional service guides are not reused for them. A previous validation timestamp describes that run, not a guarantee of source availability forever.

The 2026-10-12 batch uses one shared BS lineup, including the BS-carried J SPORTS and Green Channel services whose playlist groups are CS. Every new service is guarded by both its station label/position and the actual source service ID. No parent/subchannel or FAST equivalence is inferred.

The 2026-10-14 batch adds 17 movie, drama, and entertainment services from the shared CS lineup. Exact playlist names/IDs, source line labels, lineup positions, and event service IDs are pinned independently. Source service numbers were cross-checked against [SKY PerfecTV’s channel list](https://www.skyperfectv.co.jp/program/schedule/basic/?shrink=channel). Yesterday’s optional G.GUIDE page may expire with HTTP 404 after the 05:00 JST broadcast boundary; current/future dates, pre-boundary dates, access denials, and server failures still fail the build. The final feed must still pass every channel’s coverage and structure checks.

On 2026-12-04, the same five confirmed-live R Channel gaps were checked against Rakuten's official dated grid for December 3–8. Their exact IDs remain absent, while same-name records still have different IDs and manifest URLs. No programme data was reassigned by name. The four enabled historical mappings remain available for exact-ID recovery; `rch_37` remains unmapped. The 48-hour live build validated 43 channels and 4,052 programmes. See the [nightly review](reports/2026-12-04-live-expansion.md).

On 2026-12-05, the five confirmed-live R Channel gaps remained absent from Rakuten's official dated grid for December 4–8. Same-name records still use different IDs and manifest URLs, so no timed programmes were assigned to the exact live streams. Four historical mappings remain enabled for exact-ID recovery; `rch_37` remains unmapped. The 48-hour live build validated 43 channels and 4,039 programmes. See the [nightly review](reports/2026-12-05-live-expansion.md).
