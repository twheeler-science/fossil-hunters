# Fossil Hunters v0.3 teacher development tracker

**Status: not ready for teacher handoff.** Only the development branch changes. The production site and student releases are out of scope until approved.

## Implemented on the development branch

- Mining, return fuel reserve, emergency extraction, scanner, workshop upgrades, collection and repeatable survey contract. A return with no specimens no longer pays museum income or advances the survey contract.
- Three sequential teacher-preview expeditions: relative order, matching layers with rock and fossil evidence, and interpreting distance between timeline marks. First Descent mastery unlocks the second expedition; the later field checks require recovered specimens and award once. Banked evidence, completed expeditions, and selected expedition persist across reload. This is a prototype mission sequence, not an automatic student release system.
- Source supports a standalone private teacher build with a portrait plus all 26 recordings, captions, separate voice volume/mute, and a recordings browser. The public branch contains only the interface and packaging code, not the real portrait, recordings, or packaged HTML.
- Node 24: run `node tests/game-smoke.mjs`. Simulated DOM tests pass for mining, safe/rescue returns, no empty-return farming, mastery, expedition locks, evidence persistence, quiz retries, one-time rewards, and focused control handling. Not a browser test. The packer passes Python syntax checking.

## In progress / release gates

1. Private media: the approved brown-hat concept and original 211.35-second voice memo were recovered into authorized workspace storage. A portrait crop and 26 candidate clips were created locally; still need to listen for cutoffs, transcribe exact wording and map each clip to a cue. Do not add real likeness/recordings to this public repository; a branch is not an access boundary.
2. Private packaging: `python tools/pack_teacher_preview.py index.html /path/to/manifest.json /private/path/teacher-preview.html`. The local JSON manifest has a `portrait` WebP path and `clips` of exactly 26 distinct `{ "path", "caption", "cue" }` entries. Host only behind verified teacher-only access or deliver to Tim privately as a runnable file. Verify which route actually plays.
3. Science: prototype activities are supplementary practice for Savvas Grade 6 Topic 8, not a complete NGSS performance assessment. Verify the final sequence with Tim’s lesson pacing and curriculum; add actual comparison diagrams, timeline visuals, and a clear SCOS guided-practice → independent-transfer check. Decide weekly expedition availability outside the learner's device clock.
4. Test: actual Chromium playthrough including audio starts, subtitles, mute and volume, focus/keyboard controls, rescue/return, and save/reload. Managed SJRCS Chromebook test remains separate; check filter restrictions, scaling, key handling, and audio. Review mining economics, authentic strata/fossil communications, and museum milestones before teacher handoff.
5. Thursday readiness review stays in place; instructional Fridays are the intended release cadence, not permission to publish. No merge to main, modification of the live game, or student distribution without Tim’s approval.
