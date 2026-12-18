# Fossil Hunters development tracker

## December 15: keyboard and touch verification (development branch)

- Recovered the local Chromium runtime and tested the exact current development source with the private local pack. Real keyboard input at 1366 px and 320 px verifies native disclosures and museum reference links, normal drilling, and held or separate Return presses. The touch regression confirms a held or canceled touch drills only one tile and Up still works.
- The existing Canyon and Ancient Seafloor regressions passed at both widths, including interrupted progress, retry, one-time rewards, museum evidence, and reload. These were desktop and emulated touch checks, not a physical iPhone or school-managed Chromebook test. No game code, hosting, Classroom, or student build changes.

## December 15: preserve keyboard focus and return feedback (development branch)

- Mining shortcuts leave links, disclosures and other focused controls alone. Workshop and museum controls keep their native field behavior. The return shortcut preserves the safe-return report when held, whether or not Shift is down; a separate press still works at base.
- Ran the Node gameplay and keyboard regression and checked the patch with `git diff --check`. The local Chromium executable is unavailable. No fresh viewport, physical iPhone or managed Chromebook test, and no hosted or Classroom changes.

## December 14: restore the fast smoke check (development branch)

- Refreshed the Node fixture for the Next Step panel and the current welcome, Workshop, extraction and Canyon flows. It now asserts the exact one-time permit and Canyon payouts, checks that rescue does not count as safe evidence, and runs the keyboard guard after dismissing the welcome screen.
- `node tests/game-smoke.mjs` and `git diff --check` pass. The Node check is a fast state regression, not browser, managed Chromebook, or physical iPhone validation. No game code, assets, save format, hosted preview, production or Classroom changes.

## December 14: student rollout at the existing URL

- Tim approved promoting the complete December 14 teacher build at the same public GitHub Pages URL. Promoted only the tested HTML to main (`20b14ab`), with all previously public portrait and recordings unchanged and no edits to Classroom or the private Site.
- Exact artifact passed 1366 px desktop and 320 px emulated touch Chromium for Canyon unlock, Seafloor field evidence, museum, reload, scanner detours and interrupted progress. Same-origin previous-student-to-new fixture retained credits, depth, museum finds, expedition progress, paint and per-rig upgrades. No student records read; managed school Chromebook and physical iPhone not verified.
- Anonymous cache-busted public request returned the exact tested bytes (blob `8879569`).

## December 14: combined owner-only teacher preview

- Deployed the exact privately packed and previously browser-tested scanner-detour build from source `4958e11` on the existing owner-only preview. Verified the rebuilt package and deployment archive match that tested HTML byte for byte. It includes the interrupted-progress prompts, named marine beds, shared ash-marker evidence check, and scanner detours.
- The earlier exact-artifact tests covered desktop and 320 px emulated touch Chromium; no physical iPhone or school-managed Chromebook test. The legacy Node smoke mock fails at startup because it does not construct the Next Step panel; use the browser regressions until the mock is refreshed.
- Private deployment `appgdep_6b1fdb9e1eac81918c0ed6ede19ef274` succeeded and owner-only access was checked after publication. Public main, student link, and Classroom were not changed.

## Scanner detours (Dec. 13 evening, development branch)

- Scan keeps its straightforward routes when available. If all are blocked, it now checks for a multi-turn detour using the same accessible depth and blocked ground as the rig, available cargo slots, and actual drill fuel plus extraction reserve. No movement balance or save changes.
- Exact locally packed Chromium build passed a forced three-turn scan and real recovery at desktop and 320 px emulated touch; blocked movement spends no fuel and the scanner respects last-slot cargo. Existing Canyon, Seafloor, and interrupted progression checks also ran. No hosted preview update, managed Chromebook or physical iPhone test, or changes to the student build or Classroom.

## Friday student release (Dec. 11)

- Approved five-tier student build deployed to the existing Science Game Lab URL. Main `3e49d77`, approved exact artifact verified byte-for-byte at GitHub Pages. No Classroom edits, no merge, no private features added to this release.
- Anonymous Chromium live welcome, Start Drilling, 5 m drill and Legendary field guide verified. Disposable same-origin prior-v0.3 fixture kept banked stromatolite, now Legendary, credits, depth and expedition count. School-managed Chromebook remains unverified.

## Field log for relative layer age (Dec. 11, private preview)

- After safely banked field finds from two labeled strata, optional camp log shows the A–D rock column, recorded finds, and a reveal explaining why a lower undisturbed layer formed earlier. Excludes exchange-only specimens and forest finds; no score or gate.
- Code `5682ef2`. Chromium checked A/C field sample fixture, excluded B exchange and forest samples, keyboard reveal, and drill/return display. Private deployment `appgdep_6b1be530099c8191812141a72e0d44d6`. Public main and Classroom unchanged by this development run. Managed Chromebook and narrow viewport not tested in this pass.

## Distinct drill rig silhouettes (Dec. 10 ET, teacher preview only)

- Trail Rig is a continuous-track crawler, Scout is a low survey buggy with a radar mast, and Deep Bore is a broad armored rig with a large stepped drill. One sprite renderer drives Workshop thumbnails, the equipped display, and mining. Stats, unlocks, saves, and paint rules are unchanged.
- Code `40f2f1f`. Chromium test fixture equipped all three with Wildcat paint, verified different Workshop images, and drilled one step with Deep Bore. Private deployment `appgdep_6b1b577a2f2881918210a477c2b245b2`. Friday’s approved student artifact is unchanged.

## Fossil rarity (Dec. 10, teacher preview and staged Friday candidate)

- Five in-game specimen tiers: Common, Uncommon, Rare, Ultra Rare and Legendary. Expedition-specific field-guide clues; Ultra Rare cone and Legendary stromatolite are field finds only. Chroma remains paint-only. Existing save keys and specimen IDs are unchanged.
- Code `bef0b64`. Node compiled all scripts and checked 240 generated maps; Chromium verified the field guide and single drill step, plus seeded Legendary discovery, safe return and the banked museum label. Same approved portrait and 26 recordings. No managed Chromebook test for this update.
- Private teacher deployment `appgdep_6b1b3b891edc8191b672ba8170ad5796`. Rarity build staged for the approved 7 a.m. Eastern Friday release at the existing student URL. Production and Classroom unchanged at staging time.

## Retro canyon palettes (Dec. 10, private teacher preview)

- West uses turquoise rails and warm-yellow square lamps; East uses coral chevrons and bright purple rails. Matching named camp cards carry the same palette. The ridge stays striped and gauges, strata, rig paint, sound, and play rules are unchanged.
- Exact private package verified both palettes on canvas at desktop and phone widths, no color transfer to First Descent, unchanged Wildcat paint, and prior trailhead/ridge/bonus regression. Code `5dab5de`, test `7ed621b`, private deployment `appgdep_6b1b1ba14881918e1313e721ca94b4`. No public release or Classroom changes.

## Separate canyon trailheads (Dec. 10, private teacher preview)

- Two labeled camp buttons place the rig at distinct entrances without spending fuel or committing the player to a route. West is a lit survey tunnel with a shallow 35 m fossil; East is uncut rock with a rig-specific direct cost/return estimate. The ridge and lower bypass remain; First Descent is unaffected.
- Exact private package passed mobile/desktop entrance choices, free repositioning, tunnel fuel readback, safe shallow access and prior canyon detour/deep reward tests. Code `c1f263e`, deployment `appgdep_6b1b1a9147f48191a93bb6a2d7f43018`. No public build or Classroom change.

## Meaningful canyon routes (Dec. 10, private teacher preview)

- Across the Canyon offers a softer west seam and a guaranteed shallow specimen at 35 m. A fixed ridge blocks east/west crossing from 30–105 m without consuming fuel. Cross above or below it to reach the optional deep pocket; safe pocket return retains the existing +120 RC and Chroma rewards. Page directions, visible ridge and scanner detours agree. No changes to First Descent, unlocks, or existing saves.
- On the exact packed build, Chromium verified collision, unchanged fuel, detour estimate, shallow field-check access and the safe deep bonus. Separate rig regression preserved both rigs' fuel and saved upgrades. Code `a2fe68e`, test `69f21ce`, deployment `appgdep_6b1b197122d481918c802969162ce41a`. Public/student unchanged; physical iPhone and managed Chromebook not verified.

## Steno Institute welcome screen (Dec. 10, private teacher preview)

- An accessible welcome screen shows the approved brown-hat portrait when the private media is packed, the mission and a brief first assignment. Returning players see Continue Expedition and keep saved progress. The web browser stays silent on load; an optional button plays an original introduction, which transitions to the existing mine cue on entry.
- Exact packed build passed Chromium desktop/phone sizes, keyboard and touch entry, approved portrait decoding, silence before interaction, live music/pause and transition, first dig and saved-progress/mute regression. Code `fa28671`, test `5905989`, private deployment `appgdep_6b1b18d663cc8191b9906121e972be47`. Public main and Classroom unchanged; physical iPhone and managed Chromebook still unverified.

## Single-step touch drilling (Dec. 10, private teacher preview)

- Reproduced a single touch held for 850 ms moving 20 m before release. Touch movement is now one tile on press, never held repeat; keyboard and fine-pointer mouse still support repeat. No changes to mining cost or progression.
- Exact packed build passed a sustained touch, touch cancellation, rapid taps, Up, mouse and keyboard regression in Chromium. Physical iPhone Safari and school-managed Chromebook remain unverified. Code `bf43c0f`, test `acd507c`, owner-only deployment `appgdep_6b1b17fbe7dc8191b03195be96b4655b`. Public build and Classroom unchanged.

## Drill input responsiveness (Dec. 10, private teacher preview)

- Reproduced a quick Up press being lost between animation frames. Initial direction input moves one tile immediately; a hold repeats after an initial delay. Pointer release, cancellation and lost capture stop repeats. Up at 0 m now reports that the rig is already at the surface. No change to fuel, excavation or return rules.
- Exact packed build verified in desktop and touch Chromium: quick Up/W, on-screen tap, keyboard button activation, intentional hold and release, and surface feedback. Canyon rig/save regression also passed. Code `72f3535`, test `07d7d11`, private deployment `appgdep_6b1b17446a2c8191b70adc6a79ba1ec4`. Public game and Classroom unchanged.

## Workshop rig comparison (Dec. 10, private teacher preview)

- Compare each rig’s actual scan range, cargo slots, fuel capacity and drill level before equipping. Rock fuel is compared at the same drill level, so the intrinsic Scout and Deep Bore tradeoffs are not confused with upgrades. Locked cards show starting specifications; unlocked cards reflect the individual rig’s saved upgrades. No balance, save or spending rules changed.
- Chromium verified starting and saved values, accessible descriptions, touch equip, upgrade and reload at 390 and 1280 px. Canyon rig performance/migration regression passed, as did the forest museum field note on the exact packed build. Code `836fbd8`, test `929ac01`. Owner-only deployment `appgdep_6b1b12877d808191be3d690de44ec94b` includes the previously queued field note. Production and Classroom unchanged; school-managed Chromebook test pending.

## Fossil ginkgo field note (Dec. 10, development branch)

- The forest museum wing now offers a collapsed, optional [National Park Service comparison](https://www.nps.gov/pefo/learn/nature/ginkgo-biloba.htm) of a fossil ginkgo with a living leaf. It distinguishes the fictional dig from a real park and game rarity from real evidence. No new question, gameplay gate, external image load, or soundtrack change.
- Chromium verified that the note stays in the forest wing, opens with touch/keyboard, and fits on desktop and mobile with outside network blocked. Code `99e345e`, test `f96561d`. Included in the next owner-only teacher preview alongside Workshop rig comparison; main and student game unchanged.

## First Descent audio revision (Dec. 10, private teacher preview)

- Replaced the original mining loop with “Beneath the Quiet”: 63 BPM, sparse brushed drums, low sustained harmony, and delayed electric-key notes. Scope limited to First Descent. The six other tracks rendered identically to the previous build.
- Desktop and touch-width Chromium verified area transitions, actual narration ducking, and audio controls. Offline renders passed without clipping. Code `d054378`; owner-private deployment `appgdep_6b1adf48f18481919538f00a9aa8a41d`. Student version, main and Classroom unchanged.

## Area soundtracks (Dec. 10, private teacher preview)

- Four original lo-fi arrangements distinguish First Descent, Across the Canyon, Between the Marks and Petrified Forest. The museum has a percussion-free chamber waltz; the garage has bass, shuffled drums and metallic accents. Research has its own subdued cue. All are synthesized locally with no soundtrack downloads or licensing dependencies.
- Verified live Chromium playback and transitions on desktop and phone widths, actual narration ducking and recovery, independent effects and music switches, and saved volume and mute. All seven offline renders had distinct waveforms and no clipping. Source `4f980b1`; test `1bc436c`. Owner-private deployment `appgdep_6b1ade640fb481918a7308230f3ab40e`; student game, main and Classroom unchanged. Managed-school Chromebook remains unverified.

## Workshop permit help and paint pairs (Dec. 10, private teacher preview)

- Locked Drill, Fuel tank, Cargo rack and Scanner upgrades now show the Deep Survey Permit and exact price. “How to unlock” explains the next step using current document count and links back to the mine or straight to the Research Lab. Viewing help spends nothing; the original price and unlock rules are unchanged. Code `3d29e11`.
- Uncommon: Survey Stripe and Rose Quartz. Rare: Strata Silver and Amethyst Pearl. Chroma: Canyon Chroma and Aurora Chroma. Each pair unlocks together through its existing milestone. Factory, Wildcat and existing saved finishes are unchanged. Finishes change appearance only. Code `07c9480`.
- Chromium keyboard and touch passed progress at 0/1/3 strata, all four upgrade disclosures, the permit path and a post-unlock purchase, all tier gates and swatches, cosmetic stat invariance, old paint compatibility, rig/canyon rewards and forest replay. Published only to the owner-private preview, deployment `appgdep_6b1add88fb948191b030dae1141b3d3e`. Production, main and Classroom unchanged; school-managed Chromebook verification remains pending.

## Petrified Forest (Dec. 10, private teacher preview)

- A fourth, optional area unlocks with the Deep Survey Permit. First Descent and the existing Canyon-to-Timeline unlock order are unchanged. Surface wood rewards lateral travel; shallow forest beds have ginkgo impressions and a concealed conifer cone. New surveys vary placements. A safe return with a cone earns a one-time +100 RC.
- Three new field-only specimen IDs, each with an embedded real specimen photo and individual credit. The original eight cases and pack pool are unchanged; the new fossils fill a separate museum wing. The area is fictional and reminds players to leave real park fossils in place. Its short field check asks what preserved ring patterns support, not for an exact age.
- Keyboard and touch Chromium passed the existing research unlock, randomized forest generation, surface scan and collection, rarity discovery, bonus once, museum wing, old collection, and reload. Original photo, Steno plaque, and rig regressions passed. Code `db2994b`, test `c5316b9`. Private deployment `appgdep_6b1ada4cdedc8191a294226c29d5b9cf`; student game and Classroom unchanged. School-managed Chromebook verification remains pending.

## Real fossil specimen photos (Dec. 10, private teacher preview)

- Discovery cards now show eight distinct real specimen photos, labeled as examples, with source, license, alt text, and resize attribution. Images are embedded (about 305 KB additional HTML); no school network request is needed to view them. Facts, game rarity, narration, and quick notices for routine duplicates are unchanged.
- Fixed a touch issue where the same tap that uncovered a fossil could activate Continue. Chromium verified each photo through excavation on desktop and at a 390 × 650 touch viewport: image decoding without external network, Continue visibility, keyboard/touch activation, focus return, and fast duplicate feedback. Source `0892e11`; regression `5e2e434`.
- Published to the owner-only teacher preview (deployment `appgdep_6b1ad65b351081918c7231f10f4a99e4`). Main, the student game, and Classroom are unchanged. School-managed Chromebook verification is still pending.

## Steno museum artifact (Dec. 10, development branch)

- The optional museum plaque now includes the public-domain shark-head and teeth engraving published with Steno’s 1667 study, with a source credit, alt text, and one optional observation. The 75 KB image is embedded; the classroom network does not have to reach Wikimedia.
- The packaged build passed keyboard and touch expansion, offline image decoding, source credit, mobile layout, and return to the mine in Chromium. Code `077e03e`; hosted preview, student game and Classroom remain unchanged.

## Return fuel threshold display (Dec. 10, development branch)

- HUD, reserve display, and extraction report now show comparable fuel values. The report also says how much fuel was missing. Extraction and rewards use the same rules as before.
- Chromium on the packaged build at phone and desktop widths verified 12.60 fuel requires extraction at 115 m (0.05 short), and 12.70 returns safely. Rig comparison also passed. Code `0e8a559`. Hosted preview v19 and student game unchanged.

## Rig selection and separate upgrades (Dec. 10, private preview v19)

- The Workshop marks the equipped rig, gives each unlocked alternative a named Equip control, and explains the Research Lab requirement for locked rigs. Swapping at base is free; drill, tank, cargo and scanner upgrades are now saved per rig. Old shared levels are preserved on previously available rigs; rigs newly unlocked after migration start at base levels.
- The integrated package passed Chromium rig tradeoffs and save/reload at phone and desktop widths, three expeditions, legacy save compatibility, and extraction-report tests. Local Site preview showed the new controls. Code `5500d44`, browser regression `5eaafd7`. Dec. 10 owner-only deployment v19 also includes emergency extraction, keyboard and save-migration fixes. Public game and Classroom unchanged. Managed school Chromebook verification remains pending.

## Emergency extraction report (Dec. 10, development branch)

- An emergency return now explains available versus required fuel, intact fossils kept, credits earned and reduced, and the missed deep survey reward when applicable. It ends with a fuel-reserve tip. Safe returns remain nonblocking; no change to rewards or fossil handling.
- Chromium passed loaded and empty extraction, safe returns, keyboard dismissal and restoration, persisted rewards, deep survey, and save continuity on the locally packaged candidate. Code `93f3eca`. Hosted preview, public game, and Classroom unchanged.

## Release check: save continuity (Dec. 10, development branch)

- Carried the live one-time v0.2 import into the development source without changing the v0.3 save key. The old save stays intact and cannot take precedence over an existing v0.3 save or reappear after Reset.
- Packaged the candidate privately with the approved original media. Chromium passed clean, v0.3 and v0.2 save fixtures and all three expeditions on the exact package. Code `bf21ca7`; test `2ad42f5`.
- Pending for student release: test the exact candidate on an authorized school-managed Chromebook/profile, including keyboard after a discovery, muted captions, and banking then reloading. Preview and production are on different origins; these fixture results do not verify real student saves. Keep production and Classroom unchanged pending those checks and explicit approval.

## Keyboard access to research and game dialogs (Dec. 10, development branch)

- Research questions and feedback now receive focus as they open. Tab and Shift+Tab stay inside dialogs, the play area behind them is inactive, and Escape safely leaves ordinary dialogs without resetting progress or spending credits. Fossil cards still use Continue and return to the drill.
- Chromium verified keyboard focus and cancellation at 390 and 1280 px on the integrated audio/portrait build, with all three expedition, paint collection, Specimen Exchange, and Node smoke regressions passing. No managed school Chromebook test.
- Implementation `721c770`; keyboard test `38371a6`. Prepared for the next private preview; hosted preview, production and Classroom were not changed.

## Earned paint collection and Wildcat colors (Dec. 9, private teacher preview)

- The Workshop shows paint swatches, rarity labels, how to unlock each paint, and the equipped selection. Factory and Wildcat Blue & Green (royal blue body, green trim) are available at the start. The permit earns Uncommon Survey Stripe, the normal Canyon rock-layer field check earns Rare Strata Silver, and a safe optional deep-pocket return earns Canyon Chroma. There is no random roll, purchase, or change to rig stats.
- Chromium verified on-screen Wildcat equip, mobile progress and Rare unlock, free application, Chroma earned on both rig types, save/reload, and all three expeditions. Private deployment `appgdep_6b1a295ebc0081918b66a3580a876f7b` succeeded. Public game and Classroom unchanged.

## Scout vs. Deep Bore prototype (Dec. 9, private teacher preview)

- Trail Rig is unchanged. Earning the deep survey permit unlocks Scout (+15 m scan range, +12% fuel cost in rock) and Deep Bore (25% less fuel in rock, one fewer cargo slot). Swap for free in the workshop at base; existing upgrades carry over. No Hauler added in this prototype.
- Factory (Common), Survey Stripe (Uncommon), and Canyon Chroma are cosmetic only. The permit unlocks Survey Stripe. A safe return with the optional canyon pocket specimen unlocks Canyon Chroma, with no random roll or cost. Paint applies to every rig and saves separately from the loadout.
- Same controlled Chromium canyon route: Scout spotted the optional pocket from the central shaft; Deep Bore had to scan farther east. At 135 simulated meters the displayed fuel was 18 for Scout and 42 for Deep Bore; both banked safely. Verified legacy save defaults, switching/carryover, paint neutrality and persistence, desktop/narrow layout, and all three expeditions. Managed school Chromebook not tested.
- Code `177fa30`; private deployment `appgdep_6b1a27c6d3c48191beeb600d1776a226` succeeded. Production and Classroom unchanged.

## Dig pacing and optional fieldwork (Dec. 9, private teacher preview)

- Across the Canyon still allows a shallow return and immediate field check. Optional 135 m deep pocket gives +120 RC once for a safe return; Scanner II can spot it from the central shaft near 110 m, while the basic scanner works by scouting east. Emergency extraction preserves the fossil but not the bonus.
- First finds and meaningful field leads keep the illustrated card. Ordinary duplicates use a brief cargo notice without interrupting drilling; field rewards, museum facts and the rare narration limit are retained.
- Optional two-click base-camp prototype compares the relative order of two rock layers using banked field finds only. It has no reward or progression gate and never opens automatically. No worksheet or label-building step was added.
- Verified new interactions on Chromium, including touch for evidence, both scanner routes, safe return and recovery, and all three expeditions. Managed school Chromebook not tested. Private Site deployment `appgdep_6b1a229a0ef08191be0c395cf5a6a510` succeeded; public game and Classroom unchanged. Implementation `1e8d2c1`.

## Bottom drill controls (Dec. 9, private teacher preview)

- Following Tim’s playtest feedback, the drill, Scan, and Return controls now sit below the mine in a bar that stays within reach while scrolling. Depth, fuel, cargo and first-job guidance remain above the mine. Opening the scanner brings the mine into view if the control bar would otherwise cover it on a short display.
- Verified desktop and touch layouts (1280×720 and 390×844), keyboard drill and return, scanner routes, and the full three-expedition Chromium run. Private deployment `appgdep_6b1a1f8eefbc8191a4eba567181d9db4` succeeded. Student game and Classroom unchanged.

## Student playtest improvements (Dec. 9, private teacher preview)

- The first job now sits with the sticky gauges and drill controls; Mr. Wheeler’s captions are above the mine. Keyboard movement and Return still work after pressing a drill control.
- The first scan offers nearby and farther real deposits while preserving the dependable straight-down route. Route estimates include rock/tunnel movement costs, free cargo slots, the permit, and the fuel reserve at the destination. The first scanner covers 25 simulated meters; the first upgrade reaches 40. No reward is granted for refueling at the surface.
- Both Between the Marks questions use a visual six-inch model ruler. Students select the two endpoints by tap or keyboard before answering; selecting zero gives specific feedback. Retrying a numerical mistake resets the current ruler question.
- Verified the integrated media build in Chromium at 1280×720 and 390×844, including desktop keyboard and touch ruler, fresh three-expedition progression, scanner/garage, museum and audio regressions. The managed school Chromebook has not been verified. Development code `bf24300`, regression tests through `2853cc9`. Private deployment `appgdep_6b1a1cbe7a688191a00c43cc222e9ccb` succeeded. Public game and Classroom were not changed.

## Released Dec. 9, 2026

- v0.3 replaced v0.2 at https://twheeler-science.github.io/fossil-hunters/ with teacher approval for this public build, including portrait and original voice. Production commit `29aa4aa`. Verified hosted release label, drilling, portrait, and voice/caption controls in Chromium. Exact package passed all three expedition playthroughs and the v0.2 save migration/reset test. Managed school Chromebook is not independently tested.
- The only Classroom post with the direct link is Science Game Lab. The download-only item was removed. The private teacher Site is a separate preview, not the student link.
- Future changes remain on this development branch until explicitly approved. Next priorities are evidence diagrams, accessibility, feedback, and mining/museum balance.

## Museum and dialogue development preview (Dec. 9)

- The museum is a separate walkable gallery at base, with eight selectable exhibit cases, secured finds, specimen labels and collection milestones. Keyboard arrow/WASD and E, as well as on-screen controls, work. Players return to the same mine after leaving the gallery.
- Removed the recordings browser. Dialogue now plays from gameplay events: expedition start, discovery, fuel warning, rescue, research, museum arrival and inspection. Captions remain available with audio muted. Original assets are injected into the separate test build using the existing packer; do not publish the next version without approval.
- Chromium passed `tests/test-gallery.py` at 1366 px and 414 px using the original media; passed the three-expedition regression and existing Node smoke tests. Managed school Chromebook not independently verified. Public v0.3 and its Classroom link were left unchanged.
- Preserve the existing live one-time v0.2 save-migration logic when packaging the next authorized public update.

## Default voice and area soundtracks (private preview)

- Recorded voice starts enabled on a new profile and starts on the first drill interaction; a chosen mute persists locally. Music has original instrumental loops for base camp, the mine, research, and the museum. Independent mute and volume persist; music lowers while a voice clip plays. No soundtrack assets are downloaded.
- Headless Chromium verified all four music states, default voice on first drill, volume, mute/reload, voice-over-music, and gallery behavior at 1366 and 414 px. Public v0.3 was not changed.

## Sound effects and independent audio controls (private preview)

- Distinct short sounds for drilling, finds, rare finds, scanning, docking, rescues, museum movement and exhibit inspection, and research success. Voice, Music, and Sound Effects have independent toggles and volume controls. Sound Effects mute and volume persist.
- Real Chromium sound-effects browser test passed six UI events, independent toggles, mute routing, stored volume, and narrow layout. Music/voice and gallery browser regression passed. Production unchanged.

## Mine and museum visual pass (private preview)

- Illustrated base camp skyline, four cached rock textures, visible strata labels, shaded excavated tunnels, rover sprite with headlamp, and individually drawn fossils. Museum cases use matching fossil illustrations, glass reflections, and a framed floor plan. No gameplay rules changed.
- Inspected Chromium screenshots at surface/depth and in the museum. Verified deeper digging, specimen artwork, full expedition regressions, and narrow layout. The visual pass is in private preview only; production remains unchanged.

## Illustrated discoveries (private preview)

- Each fossil find opens a pause card with the fossil’s illustration, a short fact, game rarity, and simulated stratum/depth. Continue returns at the same location; fuel and movement are frozen while reading. Game rarity and simulated placement do not claim real-world rarity or age. Specimens still enter the museum only after being banked. Fossil fact references: [NPS fossil overview](https://www.nps.gov/subjects/fossils/about-fossils.htm), [Katmai fossils](https://www.nps.gov/katm/learn/nature/fossils.htm), [Grand Canyon fossils](https://www.nps.gov/grca/learn/nature/fossils.htm), and [brachiopods](https://www.nps.gov/articles/000/fossil-brachiopods.htm).
- Chromium verified the card, art, accessible focus, depth/fuel freeze, Continue, and museum banking at desktop and 390 px. Gallery, effects, soundtrack and Node tests passed. Production remains unchanged.

## Rare-only discovery narration (private preview)

- Common and uncommon finds show cards and play only a sound effect. A rare find can trigger one recorded find-specific line per expedition; the cap persists when reloading. Mission, research, museum and fuel lines are separately triggered. Chromium verified common and repeat-rare silence, first rare narration, reload persistence, and the discovery card flow. No production change.

## Specimen Exchange (private playtest)

- Museum players can trade duplicates for earned RC without selling the last of a fossil. A 140-RC pack yields a specimen with a shown 15% Rare chance, or a guaranteed Rare after four consecutive ordinary pulls. No cash, accounts, or transactions outside the save.
- Museum preserves origin: pack specimens have no field location and never advance research evidence or deep permits. Chromium verified duplicate protection, spending/cancellation, predictable rare protection across reload, field evidence isolation and narrow layout. Public release unchanged.

## v0.3 development record (historical)


## Implemented on the development branch

- Mining, return fuel reserve, emergency extraction, scanner, workshop upgrades, collection and repeatable survey contract. A return with no specimens no longer pays museum income or advances the survey contract.
- Three sequential teacher-preview expeditions: relative order, matching layers with rock and fossil evidence, and interpreting distance between timeline marks. First Descent mastery unlocks the second expedition; the later field checks require recovered specimens and award once. Banked evidence, completed expeditions, and selected expedition persist across reload. This is a prototype mission sequence, not an automatic student release system.
- Source supports a standalone private teacher build with a portrait plus all 26 recordings, captions, separate voice volume/mute, and event-triggered dialogue. The public branch contains only the interface and packaging code, not the real portrait, recordings, or packaged HTML.
- Node 24: run `node tests/game-smoke.mjs`. Simulated DOM tests pass for mining, safe/rescue returns, no empty-return farming, mastery, expedition locks, evidence persistence, quiz retries, one-time rewards, and focused control handling. The packer passes Python syntax checking. A Dec. 9 headless desktop Chromium playthrough at 1366×768 passed all three expeditions through on-screen controls, research unlocks, both later field checks and reload persistence. This was the media-free development build, not a managed Chromebook or final asset test. Caption text now remains if playback is blocked or muted; still verify this with the real media.

## Scanner camera (private playtest)

- The camera starts close to the drill and current layer. All four Workshop Scanner upgrades widen the view and scan radius, ending at the full mine width. The camera follows the drill, clamps to the mine edges and shows scanner level, current stratum and depth.
- Chromium verified all five levels, real workshop purchases, camera edges, maximum level and persistence, and the 390 px layout. Inspected starter and max screenshots. Specimen Exchange regression passed. Owner-only preview deployed; public build and Classroom unchanged.

## Steno Institute name and museum history (private playtest)

- Museum entrance has a collapsed, optional plaque with the real Nicolaus Steno and the fictional institute’s field-camp origin. A [NASA history](https://science.nasa.gov/earth/earth-observatory/nicolaus-steno/) link distinguishes historical facts from game lore. Desktop keyboard and mobile touch expansion, collapse, and return to the mine passed in Chromium. Production unchanged.

## Rig Workshop and expanded Steno story (private playtest)

- Base camp opens a separate illustrated service garage with four real upgrade stations, visible rig attachments, earned credit balance, permit messages, and its own original music loop using the existing controls. Keeps established prices and save data. Workshop checks, all five scanner stages, and the full three-expedition regression passed in Chromium.
- The expandable museum plaque now leads with Steno’s 1666 shark observation, the 1669 sediment and layer explanation, and a brief biographical note. The fictional field-camp history is explicitly marked. Keyboard, touch, collapse, and narrow layouts passed; owner-private deployment confirmed. No public release.

## Drill dashboard (private playtest)

- The mine has a sticky digital depth/stratum, fuel and cargo HUD above the canvas. Fuel and cargo have readable counters and meters. Fuel marks the amount needed to return; contextual labels warn when to return or when reserve is insufficient, and flag a full hold. It does not change the underlying economy.
- Chromium verified sticky positioning, actual drilling and specimen collection, warning states, return reset, 320 px and 390 px layouts, and the existing workshop and all three expedition flows. Public build unchanged.

## Rock-Layer Mystery (private playtest)

- Expedition 2 keeps the Savvas-aligned shell X example for practice, then uses two fictional labeled outcrops as independent transfer. Players need both rock type and fossil evidence, not matching color, height, or either clue alone. The figures use contrasting patterns as well as text; they do not claim an absolute age.
- A field find must be banked before entry. Desktop and 390 px Chromium checks covered both plausible near-misses, evidence reasoning, retries, the single reward, Expedition 3 unlock and reload. All three expeditions passed the full browser regression. Student production unchanged; the Expedition 3 diagram remains a separate future enhancement.

## In progress / release gates

1. Private media: the approved brown-hat concept and original 211.35-second voice memo were recovered into authorized workspace storage. A portrait crop and 26 clips were packaged into a private, local QA fixture using temporary captions. All 26 clips decoded in headless desktop Chromium; an actual recording played via the welcome button, 32% volume applied, mute paused without erasing the caption, and clip 26’s separate transcript panel worked. All 26 clips have edited captions and cue assignments. The current private build removes the recordings browser. Final packaged build passed the three-expedition Chromium playthrough and real-media controls. Some spoken-word nuances and a managed Chromebook remain to verify. Do not add real likeness/recordings to this public repository; a branch is not an access boundary.
2. Private packaging: `python tools/pack_teacher_preview.py index.html /path/to/manifest.json /private/path/teacher-preview.html`. The local JSON manifest has a `portrait` WebP path and `clips` of exactly 26 distinct `{ "path", "caption", "cue" }` entries. Host only behind verified teacher-only access or deliver to Tim privately as a runnable file. Standalone private HTML opens in desktop Chromium; delivered privately to the teacher. The owner-private hosted route is live and separate from production.
3. Science: prototype activities are supplementary practice for Savvas Grade 6 Topic 8, not a complete NGSS performance assessment. Verify the final sequence with Tim’s lesson pacing and curriculum; add actual comparison diagrams, timeline visuals, and a clear SCOS guided-practice → independent-transfer check. Decide weekly expedition availability outside the learner's device clock.
4. Test: actual Chromium playthrough including audio starts, subtitles, mute and volume, focus/keyboard controls, rescue/return, and save/reload. Managed SJRCS Chromebook test remains separate; check filter restrictions, scaling, key handling, and audio. Review mining economics, authentic strata/fossil communications, and museum milestones before teacher handoff.
5. Thursday readiness review stays in place; instructional Fridays are the intended release cadence, not permission to publish. No merge to main, modification of the live game, or student distribution without Tim’s approval.

## December 11: expedition guidance

- Added a visible Next step panel with layer progress, exact unlock requirements, and direct buttons for available checks and areas. The Deep Survey Permit still opens Across the Canyon and Petrified Forest; the Canyon check still opens Between the Marks.
- Recovering the last fossil the current permit can reach adds a return-to-base cue. Banking that find opens a once-per-site prompt with the applicable check, destination, or a fresh survey site. No new unlock requirement, save-key change, or production deployment.
- The packed teacher build passed desktop and 390 px touch Chromium: fresh first find, saved layer checkpoint, real Research Lab and Canyon checks, next-area buttons, reload, and a controlled last-fossil prompt followed by a new site. Managed Chromebook and physical iPhone not tested.

## December 11: Canyon camp rig choice

- Canyon trailheads now compare the Trail, Scout, and Deep Bore using each rig's own installed upgrades, with live fuel budgets for the west and direct east runs. The short west route suits the Trail, the Scout can find the optional pocket from the center shaft sooner, and Deep Bore trades cargo capacity for lower drilling fuel. No route, reward, or cosmetic is exclusive to a rig. Swaps are free at camp, leave the excavation unchanged, and preserve individual upgrade levels.
- Browser-tested in the exact packed teacher build on desktop and 390 px touch: Trail banked a west find, Scout saw the real east pocket at 110 m from center, Deep Bore banked the direct east bonus, and free switching preserved progress and upgraded Trail cargo through reload. Previous next-area and cleared-site test passed again. Managed Chromebook and physical iPhone not tested. Student production unchanged.

### Student rollout

Tim approved the Canyon rig feature for the existing student URL. Ported only that feature to the student build, not other teacher-preview changes. The exact candidate passed desktop/touch play and a same-origin old-to-new fixture for credits, museum, expedition progress, paint and rig upgrades. The public host returned the matching tested artifact. No Classroom repost, storage change, or managed Chromebook test.

## December 11: make rig unlocks visible (development branch)

- First Descent now points to the locked Scout and Deep Bore cards before the Deep Survey Permit. The permit result names their tradeoffs and where to equip them. The Canyon camp introduces the comparison even when collapsed on a phone. The permit already unlocks both rigs and Canyon together; no new rig gate, balance change, or save migration.
- Exact packed Chromium at desktop, 390 px, and 320 px verified locked preview, permit, actionable compare/equip controls and the existing next-area flow. The separate Canyon desktop/touch regression verified each of the three route advantages and save preservation. Source `c829f5d`, test `a842b51`. Staged on the development branch only; hosted teacher preview, live student game, and Classroom unchanged. Managed Chromebook and physical iPhone not tested.

## December 11: First Descent handoff (teacher preview only)

- The drill dock shows the active objective. Banking the third required stratum triggers a prompt to take the two-question field check or practice first; clearing every tile is not required. The permit reward screen has a primary Launch Next Expedition button into the existing Across the Canyon map, with its west tunnel and east challenge. Other optional destinations remain accessible without changing save keys or resets.
- Exact packed HTML passed a real fresh-profile playthrough on desktop, 390 px and 320 px touch Chromium: dug and banked all three strata, took the check, directly launched Canyon, safely banked a new fossil and resumed it after reload. Separate Canyon rig comparison and save regression also passed. No physical Safari or managed Chromebook testing.
- Private preview deployment: appgdep_6b1c80a5172081918f9865da84910bcd. Public main, student URL and Classroom were untouched. Ancient Seafloor is a next-area proposal, not implemented in this pass.

## December 11: resume after a classroom interruption (development only)

- Added a contextual, keyboard-focusable action beside the drill goal at camp: start the field check, launch Canyon, or resume the Canyon mystery. The welcome screen identifies the next action, and the drill dock tells players with cargo to return to base to save it. The game still does not save unbanked cargo or tunnels; no save key, economy or unlock rules changed.
- The exact packed candidate passed desktop and 320 px touch Chromium starting with real discoveries in a fresh profile, reloading after the third stratum and after accepting the permit, handling a wrong answer, preserving banked fossils and granting the permit payout exactly once. The original uninterrupted playthrough also passed at 1366, 390 and 320 px. No hosted teacher or public update this pass; no physical iPhone or school-managed Chromebook test.

## December 12: Ancient Seafloor (development only)

- The Canyon mystery now opens a separate fictional Chesapeake dig in addition to Between the Marks. Shell Bench and Deep Channel have distinct terrain, fuel demands, and specimens. Three new specimen IDs are appended without changing save keys. Marine bank progress and its own museum wing keep the new finds separate from First Descent evidence and from exchange packs.
- Maryland layers in the model are youngest St. Marys, then Choptank, then oldest Calvert. A short optional check uses rock-layer position, not rarity or depth as an age. Source: [Maryland Geological Survey](https://mgs.md.gov/geology/fossils/maryland_state_fossil_shell_fs.html). The three discovery cards use labeled illustrations until exact real photo files and credits can be verified; no private assets were committed.
- Code `66073b3`; browser test `9c03767`. Exact packed build passed Chromium desktop and 320 px emulated touch: locked before Canyon check, direct launch, banked both shallow shells and deeper tooth, corrected a rarity-based answer, opened the full wing, and resumed after reload. Existing First Descent/Canyon resume also passed. No physical iPhone or school-managed Chromebook test. Kept the hosted teacher preview, public main, and Classroom unchanged.

## December 12: Ancient Seafloor photo-backed private preview

- Added three local, web-optimized reference photographs: Ecphora example by RealGatba (CC0; locality not documented), Smithsonian Choptank scallops EO50966 (CC0), and documented Calvert Formation tooth from Schwenk et al., Fig. 3A (CC BY 4.0; cropped and resized). Credit, source, licensing and alt text are visible on the fossil cards. The simulated dig is not one real cliff.
- Code `963f388`, test `70ce07b`. The exact packed artifact passed 1366 px desktop and 320 px emulated touch Chromium with the context offline: all three pictures decoded with credits, and the complete dig, optional check, museum wing and saved reload worked. Separate fresh First Descent-to-Canyon interrupted-save regression passed both widths. No physical iPhone Safari or school-managed Chromebook test.
- Owner-only preview deployed successfully: `appgdep_6b1d5e3951608191a1d7b65a1ce81aa1` (source `0ee5733`). Student game, public main, sharing, and Classroom unchanged.


## December 12: Ancient Seafloor map-label correction (development only)

- Replaced the generic Stratum overlay in Ancient Seafloor with St. Marys, Choptank, and Calvert at the same bed starts used by the HUD and fossil cards. The standard labels remain in non-marine expeditions; no change to fossil placement, save data, difficulty, or unlocks.
- Code `e933584`; test `7df4e36`. Exact privately packed build passed desktop (1366 px) and emulated touch (320 px) Chromium: all three marine map labels, no generic Stratum labels there, correct Calvert HUD, fossil cards and credits, rarity reasoning, museum completion and reload. Fresh First Descent–Canyon interruption and single-payout regression also passed. No physical iPhone or managed Chromebook test.
- This correction is on the development branch only. The owner-only preview is still the prior photo-backed build; student production and Classroom are unchanged.

## December 13: Ancient Seafloor shared ash marker (development only)

- After the existing layer-order question, the optional Ancient Seafloor check shows two labeled, fictional undisturbed outcrops with ash from the same eruption. Players choose a relative order and its evidence, using both fossil beds’ positions around the shared event instead of rarity, screen height, or a numeric age. The diagram has a labeled top-to-bottom reading order. Incorrect answers show an explanation and retry that item without awarding credits. This is ungraded practice, not a standalone performance assessment.
- Code `170c82b`; test `cad6b22`. The exact packed candidate passed Chromium at 1366 px desktop and 320 px emulated touch through Canyon, the real Shell Bench and Deep Channel finds, image credits offline, both evidence checks, one 180 RC award, museum, and reload. Separate fresh First Descent-to-Canyon interruption regression passed both widths. No saved data format changes; previously completed marine checks stay complete. No managed Chromebook or physical iPhone test.
- Staged on the development branch. No hosted teacher preview, main, student release, or Classroom changes in this pass.


## December 16: Readable first-permit rock profiles (development only)

- Added top-to-bottom, text-labeled rock profiles to selected First Descent guided and independent questions. Each check uses its own layer labels, with no age labels or highlighted answers. Existing questions, feedback, permit reward, and saves are unchanged.
- Node smoke and the privately packed game passed real Chromium at 1366 px and 320 px emulated touch: diagram order and fit, wrong-answer exit and retry, one permit payout, and Canyon resume. No managed Chromebook, physical iPhone, hosted preview, student release, or Classroom changes.

## December 16 afternoon: Keep the rock profile beside its feedback (development only)

- First Descent now keeps the same labeled rock profile beside guided-correct and incorrect-answer explanations, including an incorrect independent response. Text-only questions still give text-only feedback. This changes neither the questions and answers nor the progression, payout, or storage.
- The exact privately packed build passed Node smoke and desktop 1366 px / emulated touch 320 px Chromium. Tests covered layer order on the feedback screens, modal focus, returning to base after a wrong answer, one permit payout, and Canyon resume. No managed Chromebook, physical iPhone, hosted preview, main, student release, or Classroom changes.

## December 17 morning: Seafloor reload regression (development only)

- Keep the offline fossil-photo check, then restore connectivity before reloading the file-based browser fixture. This isolates saved-game verification from offline navigation; no game code or save format changed.
- The exact December 16 candidate passed Chromium at 1366 px desktop and 320 px emulated touch: Canyon-to-Seafloor unlock, three offline fossil photos, shared ash evidence, a single payout and museum progress retained after reload. No managed Chromebook, physical iPhone, hosting, or Classroom change.

## December 18: Reduced mining motion (development only)

- Mining now honors the browser's reduced-motion preference: the drill's treads stay still and decorative dust is hidden. Drill movement, scanning, the map, and progression are unchanged. The setting takes effect on the next frame without requiring a reload.
- The branch build passed Node smoke and actual Chromium at 1366 px and 320 px emulated touch, including canvas stability, an actual drill move, and a live preference toggle. No managed Chromebook or physical iPhone test; no preview deployment, student release, or Classroom change.

## December 18 afternoon: Verify media before the next approved release

- Development source is intentionally unpacked. Before considering a future student release, run `python tools/check_release_media.py APPROVED_STUDENT.html CANDIDATE.html` against the local, exact artifacts. The check detects a missing media bundle, changed portrait or recording, and caption or cue changes without printing media or uploading anything.
- An unchanged-media result is a packaging check, not release authorization or a substitute for browser playthroughs, save migration, or a managed Chromebook test.
