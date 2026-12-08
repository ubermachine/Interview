# Design Spec: Basic Modules Flash & Memory Trainer (`Study_Portal.html`)

**Date:** 2026-12-08  
**Target Files:** `scripts/build_portal.py`, `scripts/portal_template.html` (and generated `Study_Portal.html`, `index.html`), plus unit tests in `tests/test_flash_extractor.py`.

---

## 1. Goal & Scope

Add a **Basic Modules Flash & Memory Trainer** directly inside `Study_Portal.html` (and `index.html`) so the learner can toggle on the same page between:
- **Read Mode:** the existing full-document markdown reader.
- **Flash & Memory Mode:** a focused, single-card-at-a-time study and autoplay recall player covering **all 7 Basic Interview modules** (`01`–`07`, 188 structured Q&A cards total):
  1. `01_DotNet_Core_Basic_Interview` (35 cards)
  2. `02_SQL_Server_Basic_Interview` (30 cards)
  3. `03_Angular_Signals_Basic_Interview` (30 cards)
  4. `04_Microservices_Basic_Interview` (14 cards)
  5. `05_Concurrency_Locks_Basic_Interview` (32 cards)
  6. `06_Security_DevOps_Basic_Interview` (11 cards)
  7. `07_Real_Forum_Questions_Basic_Interview` (36 cards)

Non-basic modules (`deep`, `cheatsheet`) remain in Read Mode untouched.

---

## 2. Build-Time Card Extraction (`scripts/build_portal.py`)

### 2.1 Card Extraction Rules
Extract structured cards only from `manifest` items where `item["type"] == "basic"`.
Split each markdown file on level-2 headings (`^## `). Keep a section if and only if its body contains `**⚡ One-line answer**` or `**🗣️ Spoken answer` (this cleanly excludes non-question H2s such as `Table of Contents`, `Summary Cheatsheet`, `Part 1`, `Part 2`).

For each kept H2 section, produce a deterministic card object:
```json
{
  "id": "01_DotNet_Core_Basic_Interview::1.1",
  "moduleId": "01_DotNet_Core_Basic_Interview",
  "moduleTitle": "01. .NET Core & C# (Basic Interview)",
  "moduleIcon": "⚡",
  "indexInModule": 1,
  "headingId": "sec-1",
  "qCode": "1.1",
  "question": "How does .NET Garbage Collection manage memory across generations?",
  "askedAt": "TCS, Infosys, Cognizant, Wipro",
  "oneLine": "markdown text...",
  "spokenAnswer": "markdown text...",
  "memoryHook": "markdown text...",
  "terms": [
    { "term": "Generational hypothesis", "gloss": "most objects die very shortly after allocation", "star": true }
  ],
  "code": "markdown fenced code block or empty string",
  "followUp": "markdown text or empty string",
  "comparison": "markdown table or empty string",
  "underTheHood": "markdown text or empty string"
}
```

### 2.2 Embedding Strategy
- Serialize `flash_cards` with `json.dumps(..., ensure_ascii=False)` escaping `<` and `>` as `\u003c` and `\u003e` (matching `docsData`).
- Inject into `scripts/portal_template.html` at placeholder `<!-- FLASH_CARDS_PLACEHOLDER -->` inside `<script id="flashCardsData" type="application/json">`.
- Also add `sec-N` heading ID matching: in Read Mode, H2s get sequential IDs `sec-1`, `sec-2`, ... across all `h2` elements in `articleBody`. To guarantee **"Open in Reader"** jumps to the exact card even if a file has non-Q H2s before it, `headingId` stores the 1-based index among *all* `## ` headings in the markdown file (excluding the `# TABLE OF CONTENTS` section if any — wait: `marked.parse` turns `## ` into `<h2>`, so `headingId` = `"sec-" + (1-based H2 index in rendered document)`).

---

## 3. UI & Cognitive Memory Engine (`scripts/portal_template.html`)

### 3.1 Same-Page Mode Switch & Entry Points
- **Top Bar Mode Switch:** Segmented pill `[ 📖 Read | ⚡ Flash & Memory ]` always visible in `.top-bar-actions`.
- **Contextual CTA in Basic Docs:** When viewing a `type === 'basic'` document in Read Mode, show a compact top banner: *"🎯 35 Basic Cards ready — Launch Autoplay & Memory Drill →"* (and clicking a Basic module can optionally stay in Flash Mode if already in Flash Mode, filtering to that module).
- **Theme & Typography Compatibility:** Uses existing CSS variables (`--bg-color`, `--card-bg`, `--accent-color`, `--callout-*`, `--font-sans`, `--font-mono`), so Dark, Sepia, Light, and font-size controls work seamlessly.

### 3.2 Deck Controls & Queue Modes
- **Module Filter Chips:** `All Basic (188)` + 7 individual module pills with per-module mastery badge (`mastered / total`) + `Weak / Unseen Only` toggle.
- **Queue Order:**
  - `Due & Weak First` (SM-2 priority: due cards -> `Again`/`Hard` -> unseen -> future-due)
  - `Sequential` (Q1 → Qn)
  - `Interleaved Shuffle` (cross-module Fisher-Yates shuffle to force contextual discrimination)

### 3.3 Timed Autoplay Engine (Hands-Free Loop)
State machine with single active `requestAnimationFrame` / interval ticker (cleanly paused on tab hide or manual interaction):
- **Phase 1 — Question Flash (`qSeconds`, default `8s`, range `3s–30s`):**
  - Displays Question badge, module pill, `askedAt` companies, card progress (`12 / 188`), and an animated countdown bar + seconds remaining.
  - Optional **Mid-Cue Memory Hook** toggle: at 60% of `qSeconds` (when enabled), reveals `🧠 Memory Hook` early as a retrieval cue without spoiling the answer.
- **Phase 2 — Answer Flash (`aSeconds`, default `15s`, range `5s–45s`):**
  - Reveals **⚡ One-line Answer**, **🗣️ Spoken Answer**, and **⭐ Key Terms**.
  - Countdown bar switches accent color; when it hits `0`, smoothly transitions to next card (loops deck if `Loop` enabled, or shows session summary at end).
- **Speed Presets:** `Rapid (4s / 8s)`, `Standard (8s / 15s)`, `Deep (12s / 25s)`, plus fine sliders for Question seconds and Answer seconds.
- **Transport Bar:** `⏮ Prev (←)`, `▶ Play / ⏸ Pause (Space)`, `👁 Reveal Now (Enter)`, `⏭ Next (→)`, `🔁 Loop`.

### 3.4 Advanced Memory & Recall Techniques
1. **Progressive 4-Stage Disclosure:**
   - Stage 0: Question only (+ Feynman prompt: *"Speak or think your 1-line & 30s answer before flipping"*)
   - Stage 1: `🧠 Memory Hook` (visual analogy cue)
   - Stage 2: `⚡ One-line Answer`
   - Stage 3: `🗣️ Spoken Answer` + `🎯 Key Terms`
   - Stage 4: Optional expandable drawer for `💻 Code`, `⚠️ Likely follow-up`, `📊 Quick comparison`, `🔬 Under the hood`.
   - Keyboard `R` / `Enter` steps forward or reveals full answer; buttons let learner peek `🧠 Hook` alone before revealing the answer.
2. **Cloze Deletion / Keyword Blanks (`C` key or toggle):**
   - Replaces `⭐` priority terms (and their parenthetical acronyms, e.g., `Large Object Heap (LOH)`) inside `oneLine` and `spokenAnswer` with interactive `[ _____ ]` blank chips (showing first-letter hint on hover or clicking individual chip to reveal, plus `Reveal All Blanks`).
   - Also masks `🎯 Terms` names until clicked or revealed.
3. **SM-2 Spaced Repetition + Session Re-Queue (`1` `2` `3` `4` keys):**
   - Persisted in `localStorage` under `study_portal_flash_srs_v1` (map of `cardId -> { reps, intervalDays, ease, dueAt, lastRating, lapses }`).
   - Ratings:
     - `1: Again` — resets `reps = 0`, `intervalDays = 0`, `dueAt = now`, AND re-inserts the card 3 positions ahead in the active session queue so you re-drill it immediately.
     - `2: Hard` — short interval (`max(1, interval * 1.2)` days), slight ease penalty.
     - `3: Good` — standard SM-2 progression (`1d` → `6d` → `interval * ease`).
     - `4: Easy` — boosted progression (`4d` → `interval * ease * 1.3`).
   - Clicking a rating while paused or at Stage 2+ records SRS state and advances to the next card.
4. **Audio Read-Aloud (Web Speech API `speechSynthesis`):**
   - Optional `🔊 Voice` toggle + rate selector (`0.9x`, `1.0x`, `1.15x`, `1.3x`).
   - Speaks clean plain-text Question during Phase 1, waits for the remaining Question recall timer, then speaks One-line + Spoken Answer during Phase 2, and waits until speech finishes before advancing to the next card. Gracefully degrades (disables toggle with tooltip) if `speechSynthesis` is unavailable.
5. **Jump to Full Context:**
   - `"📖 Open in Reader"` button switches back to Read Mode, loads `card.moduleId`, scrolls directly to `card.headingId`, and pulses the heading.

### 3.5 Keyboard Shortcuts (Active in Flash Mode when not typing in an input)
- `Space`: Play / Pause Autoplay
- `Enter` / `ArrowDown`: Reveal next stage / full answer
- `ArrowRight`: Next card
- `ArrowLeft`: Previous card
- `H`: Peek Memory Hook
- `C`: Toggle Cloze Blanks
- `V`: Toggle Voice Read-Aloud
- `1` / `2` / `3` / `4`: Rate `Again` / `Hard` / `Good` / `Easy`
- `Escape`: Pause autoplay (if playing) or return to Read Mode when pressed twice / via toggle

---

## 4. Verification Plan
1. **Python Unit Tests (`tests/test_flash_extractor.py`):**
   - Verify all 7 Basic files are extracted (188 cards total, zero empty `question`/`oneLine`/`spokenAnswer`/`memoryHook`, non-empty `terms` with `star` flags, accurate `headingId` matching rendered `h2` order).
   - Verify `build_portal.py` embeds valid JSON into `Study_Portal.html` and `index.html` with zero unescaped `<`/`>` inside `<script id="flashCardsData">`.
2. **Existing QA Check:** Run `python scripts/qa_check.py`.
3. **Browser / DOM Smoke Verification:** Open `Study_Portal.html` in a real headless/UI check or Node/Python HTML verification + verify no JS syntax errors, mode switching, autoplay phase progression, Cloze blanking, and SRS `localStorage` logic.
