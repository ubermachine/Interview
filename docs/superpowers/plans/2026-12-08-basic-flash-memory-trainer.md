# Basic Modules Flash & Memory Trainer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a same-page Basic Modules Flash & Memory Trainer (`⚡ Flash & Memory` mode) to `Study_Portal.html` / `index.html` covering all 188 Q&A cards across the 7 `*_Basic_Interview.md` modules with timed hands-free autoplay, progressive disclosure, Cloze keyword blanks, SM-2 spaced repetition, interleaved shuffling, and optional Web Speech TTS read-aloud.

**Architecture:** Extract structured Q&A card JSON from the 7 `type == "basic"` markdown modules at build time inside `scripts/build_portal.py` and embed it in `<script id="flashCardsData">` inside `scripts/portal_template.html`. Implement the Flash & Memory Studio UI, Autoplay state machine, Cloze blanker, SM-2 `localStorage` scheduler, and TTS controller in `scripts/portal_template.html` using the existing theme variables and `marked.js`.

**Tech Stack:** Python 3 (build & pytest/unittest), Vanilla HTML/CSS/JS, `marked.js`, `highlight.js`, Web Speech API (`speechSynthesis`), `localStorage`.

## Global Constraints

- Extract cards strictly from the 7 `manifest` documents where `type == "basic"` (`01` through `07`, 188 cards total).
- Never break existing Read Mode (`docsData`, sidebar navigation, search, TOC, themes, font size, reading width, PDF print).
- Escape `<` and `>` as `\u003c` and `\u003e` in all embedded `<script type="application/json">` blocks.
- Preserve existing `Study_Portal.html` and `index.html` dual-output build in `scripts/build_portal.py`.
- Keep all code self-contained in the single generated HTML output (no new external runtime CDN dependencies).

---

### Task 1: Build-Time Basic Q&A Card Extractor & Unit Tests

**Files:**
- Modify: `scripts/build_portal.py:219-260` (add `extract_basic_flash_cards` and embed `<!-- FLASH_CARDS_PLACEHOLDER -->`)
- Create: `tests/test_flash_extractor.py`

**Interfaces:**
- Produces: `extract_basic_flash_cards(manifest: list[dict], workspace_dir: str) -> list[dict]` returning card dicts with keys `id`, `moduleId`, `moduleTitle`, `moduleIcon`, `indexInModule`, `headingId`, `qCode`, `question`, `askedAt`, `oneLine`, `spokenAnswer`, `memoryHook`, `terms`, `code`, `followUp`, `comparison`, `underTheHood`.
- Produces: `<!-- FLASH_CARDS_PLACEHOLDER -->` replacement in `scripts/build_portal.py:build()`.

- [ ] **Step 1: Write the failing test**

Create `tests/test_flash_extractor.py`:
```python
import json
import os
import sys
import unittest

WORKSPACE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(WORKSPACE_DIR, 'scripts'))

import build_portal


class TestFlashExtractor(unittest.TestCase):
    def test_extracts_all_seven_basic_modules(self):
        cards = build_portal.extract_basic_flash_cards(build_portal.manifest, WORKSPACE_DIR)
        modules = {c['moduleId'] for c in cards}
        expected_modules = {
            '01_DotNet_Core_Basic_Interview',
            '02_SQL_Server_Basic_Interview',
            '03_Angular_Signals_Basic_Interview',
            '04_Microservices_Basic_Interview',
            '05_Concurrency_Locks_Basic_Interview',
            '06_Security_DevOps_Basic_Interview',
            '07_Real_Forum_Questions_Basic_Interview',
        }
        self.assertEqual(modules, expected_modules)
        self.assertEqual(len(cards), 188)

    def test_every_card_has_core_memory_fields_and_terms(self):
        cards = build_portal.extract_basic_flash_cards(build_portal.manifest, WORKSPACE_DIR)
        for card in cards:
            self.assertTrue(card['id'], f"Missing id in {card}")
            self.assertTrue(card['question'], f"Missing question in {card['id']}")
            self.assertTrue(card['oneLine'], f"Missing oneLine in {card['id']}")
            self.assertTrue(card['spokenAnswer'], f"Missing spokenAnswer in {card['id']}")
            self.assertTrue(card['memoryHook'], f"Missing memoryHook in {card['id']}")
            self.assertTrue(len(card['terms']) >= 1, f"Missing terms in {card['id']}")
            self.assertRegex(card['headingId'], r'^sec-\d+$')

    def test_heading_id_accounts_for_non_question_h2s(self):
        cards = build_portal.extract_basic_flash_cards(build_portal.manifest, WORKSPACE_DIR)
        # In 03_Angular_Signals_Basic_Interview.md, "## Table of Contents" is sec-1, so Q1 is sec-2
        ang_q1 = next(c for c in cards if c['moduleId'] == '03_Angular_Signals_Basic_Interview')
        self.assertEqual(ang_q1['headingId'], 'sec-2')
        # In 07_Real_Forum_Questions_Basic_Interview.md, "## Part 1: ..." is sec-1, "## Part 2: ..." is sec-2, Q1 is sec-3
        forum_q1 = next(c for c in cards if c['moduleId'] == '07_Real_Forum_Questions_Basic_Interview')
        self.assertEqual(forum_q1['headingId'], 'sec-3')


if __name__ == '__main__':
    unittest.main()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest tests/test_flash_extractor.py -v`
Expected: FAIL with `AttributeError: module 'build_portal' has no attribute 'extract_basic_flash_cards'`.

- [ ] **Step 3: Implement `extract_basic_flash_cards` and placeholder injection in `scripts/build_portal.py`**

Add imports `re` and helper functions to `scripts/build_portal.py`:
- `_parse_heading(raw_heading)`: extracts `(q_code, question)` from headings like `"1.1: How does..."`, `"Q1: What is..."`, or `"2.1 The Classic..."`.
- `_parse_terms(terms_block)`: parses `- ⭐ **Term** — gloss` or `- ⭐ **Term**: gloss` or `- **Term** — gloss` into `[{"term": ..., "gloss": ..., "star": bool}]`.
- `_extract_sections(body)`: splits card body on standalone bold headers (`**⚡ One-line answer**`, `**🗣️ Spoken answer (30–45 seconds)**`, `**🎯 Terms the interviewer listens for**`, `**🧠 Memory hook**`, `**💻 Code**`, `**⚠️ Likely follow-up**`, `**📊 Quick comparison**`, `**🔬 Under the hood**` / `**🔬 Under the hood (optional)**`), stripping trailing `---`.
- `extract_basic_flash_cards(manifest, workspace_dir)`: iterates `item["type"] == "basic"`, splits on `(?m)^## `, tracks 1-based H2 index (`sec_idx`) across ALL `## ` sections so `headingId = f"sec-{sec_idx}"` matches `portal_template.html`'s `h2` numbering exactly, filters to sections containing `One-line answer` or `Spoken answer`.
- Update `build()` to replace `<!-- FLASH_CARDS_PLACEHOLDER -->` with XSS-safe JSON (`<` -> `\u003c`, `>` -> `\u003e`).

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest tests/test_flash_extractor.py -v`
Expected: PASS (3 tests passing).

---

### Task 2: Add Flash Cards Data Block, Top Bar Mode Switch & Studio HTML Skeleton in `scripts/portal_template.html`

**Files:**
- Modify: `scripts/portal_template.html` (CSS styles, `.top-bar-actions` mode toggle, `#flashStudio` container inside `#content-pane`, `<script id="flashCardsData">`)

**Interfaces:**
- Consumes: `<script id="flashCardsData" type="application/json"><!-- FLASH_CARDS_PLACEHOLDER --></script>`
- Produces: `#modeSwitchGroup`, `#flashStudio`, `#basicFlashBanner` DOM nodes and CSS classes matching Dark / Sepia / Light themes.

- [ ] **Step 1: Add CSS for Mode Switch, Basic Banner, Flash Stage, Countdown Progress, Cloze Chips, Progressive Layers, and Transport/SRS Bar**
  - Style `.mode-switch` pill in `.top-bar-actions` (`📖 Read` | `⚡ Flash`).
  - Style `#flashStudio` (`display: none` by default; `body.flash-mode #flashStudio { display: flex; }`, `body.flash-mode .content-container { display: none; }`, `body.flash-mode #backToTopBtn { display: none !important; }`).
  - Style `.flash-controls-bar` (module filter chips, queue mode select, weak-only toggle, speed preset pills + custom Q/A seconds inputs).
  - Style `.flash-card-stage` (single centered card max-width `880px`, timer progress bar at top, stage badges, question title, memory hook callout, one-line & spoken answer callouts, cloze blank chips `.cloze-blank` with reveal state, star terms chips, collapsible deep-dive details, SRS rating bar `Again / Hard / Good / Easy` with next-interval hints, and transport footer).

- [ ] **Step 2: Add HTML markup in `scripts/portal_template.html`**
  - Add `.mode-switch` buttons (`setAppMode('read')` / `setAppMode('flash')`) in `.top-bar-actions`.
  - Add `#basicFlashBanner` above `#articleBody` inside `.content-container` (shown only when viewing a `type === 'basic'` doc in Read Mode).
  - Add `<section id="flashStudio">` inside `#content-pane` with module chips container, queue/speed/voice toolbar, active card stage, transport bar, SRS rating buttons, and keyboard shortcut legend.
  - Add `<script id="flashCardsData" type="application/json">\n<!-- FLASH_CARDS_PLACEHOLDER -->\n</script>` right after `#docsData`.

- [ ] **Step 3: Build portal and verify HTML generation succeeds**

Run: `python scripts/build_portal.py`
Expected: `Successfully generated ...Study_Portal.html and ...index.html` without errors.

---

### Task 3: Implement Flash & Memory Engine JS in `scripts/portal_template.html`

**Files:**
- Modify: `scripts/portal_template.html` (`<script>` section)

**Interfaces:**
- Consumes: `flashCards` parsed from `#flashCardsData`, `marked`, `hljs`, `window.speechSynthesis`, `localStorage` keys `study_portal_flash_srs_v1` and `study_portal_flash_prefs_v1`.
- Produces: `setAppMode(mode)`, `launchFlashForModule(moduleId)`, `toggleAutoplay()`, `stepStageOrReveal()`, `peekHook()`, `nextCard()`, `prevCard()`, `rateCard(quality)`, `toggleCloze()`, `toggleVoice()`, `openCurrentCardInReader()`.

- [ ] **Step 1: Parse `flashCards` safely and initialize `flashState` + `localStorage` persistence**
  - Load `srsMap` (`study_portal_flash_srs_v1`) and user preferences (`qSeconds`, `aSeconds`, `midHookCue`, `clozeEnabled`, `voiceEnabled`, `voiceRate`, `loopDeck`, `queueMode`, `activeModuleFilter`, `weakOnly`).

- [ ] **Step 2: Implement Queue Builder & SM-2 Spaced Repetition Scheduler**
  - `buildFlashQueue()`: filters by `activeModuleFilter` and `weakOnly` (unseen or `reps < 2` or `dueAt <= now`), then orders by `due` (due/lapsed -> unseen -> future due), `seq`, or `shuffle` (Fisher-Yates).
  - `calculateSm2(entry, rating)`: computes `{ reps, intervalDays, ease, dueAt, lastRating, lapses }` for ratings `1` (Again), `2` (Hard), `3` (Good), `4` (Easy). Also returns human-readable interval preview labels (`Now`, `1d`, `6d`, etc.) for the 4 rating buttons.
  - When `rating === 1` (`Again`), re-insert the card 3 slots ahead in the current session queue so it returns shortly.

- [ ] **Step 3: Implement Cloze Blanker & Progressive Card Renderer**
  - `renderMarkdownClean(md)` using `marked.parse(md)`.
  - `applyClozeToHtml(html, terms, revealedSet)`: safely walks text nodes (skipping `<code>` / `<pre>` tags if needed or matching cleanly outside HTML attributes) to replace `⭐` terms (and stripped parenthetical/acronym forms like `Large Object Heap` or `LOH`) with `<button class="cloze-blank" data-cloze-idx="i">...</button>`. Clicking a blank reveals it inline; `Reveal All Blanks` reveals all on the card.
  - Render stages `0` (Question), `1` (+ Memory Hook), `2` (+ One-Line Answer), `3` (+ Spoken Answer & Key Terms), and optional collapsible `More Context (Code / Follow-up / Comparison / Under the Hood)`.

- [ ] **Step 4: Implement Timed Autoplay State Machine & Web Speech API TTS**
  - Autoplay timer runs at 100ms tick resolution updating `#flashPhaseLabel`, `#flashCountdownText`, and `#flashProgressFill` smoothly:
    - Phase `'question'`: starts at stage `0`; if `midHookCue` is on and elapsed >= 60% of `qSeconds`, advances stage to `1` (`🧠 Memory Hook` cue). When `qSeconds` elapses (and if Voice is on, after question speech completes), transitions to Phase `'answer'` and sets stage to `3` (revealing One-line + Spoken + Terms).
    - Phase `'answer'`: counts down `aSeconds` (and waits for answer speech if Voice is on), then calls `nextCard(true)`.
  - `speakText(text, onDone)`: strips markdown/HTML cleanly, cancels any prior utterance, sets selected rate, and fires `onDone` reliably (with fallback safety if speech fails/unavailable).
  - Pause autoplay cleanly on `visibilitychange` or manual navigation/editing.

- [ ] **Step 5: Wire Keyboard Shortcuts & "Open in Reader"**
  - Guard all Flash Mode keyboard shortcuts when `document.body.classList.contains('flash-mode')` and `document.activeElement` is not an `<input>` / `<select>` / `<textarea>`.
  - `openCurrentCardInReader()`: switches `setAppMode('read')`, calls `selectDoc(docIdx)` for `card.moduleId`, then scrolls to `document.getElementById(card.headingId)` with `.highlight-pulse`.

---

### Task 4: Rebuild Portal, Extend Verification Tests & Run Full QA

**Files:**
- Modify: `tests/test_flash_extractor.py` (add built HTML & JS structural verification tests)
- Run: `python scripts/build_portal.py`, `python -m unittest tests/test_flash_extractor.py -v`, `python scripts/qa_check.py`, and headless JS syntax/runtime verification via Node (if installed) or Python HTML parser.

- [ ] **Step 1: Add built-HTML verification tests to `tests/test_flash_extractor.py`**
  - Verify `Study_Portal.html` and `index.html` parse `#docsData` and `#flashCardsData` as valid JSON with 23 docs and 188 flash cards, and contain no raw `<!-- FLASH_CARDS_PLACEHOLDER -->`.
- [ ] **Step 2: Run `python scripts/build_portal.py` and verify output**
- [ ] **Step 3: Run `python -m unittest tests/test_flash_extractor.py -v` and `python scripts/qa_check.py`**
- [ ] **Step 4: Verify JavaScript syntax inside `Study_Portal.html`** (extract inline `<script>` and run `node --check` if Node is available, or verify DOM/runtime behavior).
