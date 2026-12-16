#!/usr/bin/env python3
import os, json, re, sys

WORKSPACE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_FILE = os.path.join(WORKSPACE_DIR, 'scripts', 'portal_template.html')
PORTAL_FILE = os.path.join(WORKSPACE_DIR, 'Study_Portal.html')
INDEX_FILE = os.path.join(WORKSPACE_DIR, 'index.html')

manifest = [
    {
        "id": "00_Terminology_Master_Key",
        "filename": "00_Terminology_Master_Key.md",
        "title": "00. Terminology Master Key",
        "badge": "🔑 Term Key",
        "type": "cheatsheet",
        "icon": "🧠",
        "domain": "00. Terminology & Recall"
    },
    {
        "id": "01_DotNet_Core_Basic_Interview",
        "filename": "01_DotNet_Core_Basic_Interview.md",
        "title": "01. .NET Core & C# (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "⚡",
        "domain": "01. .NET Core & C# Internals"
    },
    {
        "id": "01_DotNet_Core_Deep_Dive",
        "filename": "01_DotNet_Core_Deep_Dive.md",
        "title": "01. .NET Core & C# (Indian Senior Rounds)",
        "badge": "🇮🇳 Indian Hitlist",
        "type": "deep",
        "icon": "⚡",
        "domain": "01. .NET Core & C# Internals"
    },
    {
        "id": "02_SQL_Server_Basic_Interview",
        "filename": "02_SQL_Server_Basic_Interview.md",
        "title": "02. SQL Server Tuning (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "🗄️",
        "domain": "02. SQL Server & Performance Tuning"
    },
    {
        "id": "02_SQL_Server_Deep_Dive",
        "filename": "02_SQL_Server_Deep_Dive.md",
        "title": "02. SQL Server Tuning (Deep Dive)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🗄️",
        "domain": "02. SQL Server & Performance Tuning"
    },
    {
        "id": "02_SQL_Server_Performance_Tuning",
        "filename": "02_SQL_Server_Performance_Tuning.md",
        "title": "02. SQL Server Performance Tuning",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🗄️",
        "domain": "02. SQL Server & Performance Tuning"
    },
    {
        "id": "03_Angular_Signals_Basic_Interview",
        "filename": "03_Angular_Signals_Basic_Interview.md",
        "title": "03. Angular & Signals (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "🅰️",
        "domain": "03. Angular 17/18 & Signals"
    },
    {
        "id": "03_Angular_Signals_Deep_Dive",
        "filename": "03_Angular_Signals_Deep_Dive.md",
        "title": "03. Angular & Signals (Deep Dive)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🅰️",
        "domain": "03. Angular 17/18 & Signals"
    },
    {
        "id": "03_Angular_Signals_RxJS",
        "filename": "03_Angular_Signals_RxJS.md",
        "title": "03. Angular Signals + RxJS",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🅰️",
        "domain": "03. Angular 17/18 & Signals"
    },
    {
        "id": "04_Microservices_Basic_Interview",
        "filename": "04_Microservices_Basic_Interview.md",
        "title": "04. Microservices (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "🌐",
        "domain": "04. Microservices & Distributed Systems"
    },
    {
        "id": "04_Microservices_Deep_Dive",
        "filename": "04_Microservices_Deep_Dive.md",
        "title": "04. Microservices (Deep Dive)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🌐",
        "domain": "04. Microservices & Distributed Systems"
    },
    {
        "id": "04_Microservices_SystemDesign",
        "filename": "04_Microservices_SystemDesign.md",
        "title": "04. Microservices System Design",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🧩",
        "domain": "04. Microservices & Distributed Systems"
    },
    {
        "id": "05_Concurrency_Locks_Basic_Interview",
        "filename": "05_Concurrency_Locks_Basic_Interview.md",
        "title": "05. Concurrency & Locks (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "🔒",
        "domain": "05. Concurrency & Race Conditions"
    },
    {
        "id": "05_Concurrency_Locks_Deep_Dive",
        "filename": "05_Concurrency_Locks_Deep_Dive.md",
        "title": "05. Concurrency & Locks (Deep Dive)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🔒",
        "domain": "05. Concurrency & Race Conditions"
    },
    {
        "id": "06_Concurrency_RaceConditions_EventDriven_Fixes",
        "filename": "06_Concurrency_RaceConditions_EventDriven_Fixes.md",
        "title": "05. Concurrency & Race Conditions (Enterprise Fixes)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🔒",
        "domain": "05. Concurrency & Race Conditions"
    },
    {
        "id": "06_Security_DevOps_Basic_Interview",
        "filename": "06_Security_DevOps_Basic_Interview.md",
        "title": "06. Security & DevOps (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "🛡️",
        "domain": "06. Security, Testing & DevOps"
    },
    {
        "id": "06_Security_DevOps_Deep_Dive",
        "filename": "06_Security_DevOps_Deep_Dive.md",
        "title": "06. Security & DevOps (Deep Dive)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🛡️",
        "domain": "06. Security, Testing & DevOps"
    },
    {
        "id": "07_Security_Testing_DevOps_AdjacentSkills",
        "filename": "07_Security_Testing_DevOps_AdjacentSkills.md",
        "title": "06. Security, Testing & DevOps (Adjacent Senior Skills)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "🛡️",
        "domain": "06. Security, Testing & DevOps"
    },
    {
        "id": "07_Real_Forum_Questions_Basic_Interview",
        "filename": "07_Real_Forum_Questions_Basic_Interview.md",
        "title": "07. Real Forum Qs (Basic Interview)",
        "badge": "🟢 Basic Q&A",
        "type": "basic",
        "icon": "💬",
        "domain": "07. Forum & Production War Stories"
    },
    {
        "id": "07_Real_Forum_Questions_Deep_Dive",
        "filename": "07_Real_Forum_Questions_Deep_Dive.md",
        "title": "07. Real Forum Qs (Deep Dive)",
        "badge": "🟣 Deep Dive",
        "type": "deep",
        "icon": "💬",
        "domain": "07. Forum & Production War Stories"
    },
    {
        "id": "08_Master_Cheatsheet_Quick_Ref",
        "filename": "08_Master_Cheatsheet_Quick_Ref.md",
        "title": "08. Master Cheatsheet & Formulas",
        "badge": "⚡ Cheatsheet",
        "type": "cheatsheet",
        "icon": "🚀",
        "domain": "08. Quick Revision & Cheatsheets"
    },
    {
        "id": "08_Real_Forum_Questions_DotNet_SQL_India",
        "filename": "08_Real_Forum_Questions_DotNet_SQL_India.md",
        "title": "08. Real Forum Indian Top 50",
        "badge": "🇮🇳 Indian Hitlist",
        "type": "deep",
        "icon": "🎯",
        "domain": "08. Quick Revision & Cheatsheets"
    },
    {
        "id": "09_DotNet_CLR_Ultra_Deep_Niche_Internals",
        "filename": "09_DotNet_CLR_Ultra_Deep_Niche_Internals.md",
        "title": "09. CLR Ultra-Deep Internals Appendix",
        "badge": "🔬 CLR Internals",
        "type": "deep",
        "icon": "🧠",
        "domain": "09. CLR Ultra-Deep Internals"
    },
    {
        "id": "notes_00_Quick_Gists_Notes",
        "filename": "notes/00_Quick_Gists_Notes.md",
        "title": "Notes Hub: Quick Gists Index",
        "badge": "📝 Notes Hub",
        "type": "notes",
        "icon": "🗂️",
        "domain": "10. Personal Quick Notes (Gists)"
    },
    {
        "id": "notes_01_CSharp_OOP_Design_Patterns",
        "filename": "notes/01_CSharp_OOP_Design_Patterns.md",
        "title": "C# OOP, SOLID & Design Patterns",
        "badge": "📝 Notes",
        "type": "notes",
        "icon": "🧱",
        "domain": "10. Personal Quick Notes (Gists)"
    },
    {
        "id": "notes_02_CSharp_Delegates_And_DI",
        "filename": "notes/02_CSharp_Delegates_And_DI.md",
        "title": "C# Delegates & Dependency Injection",
        "badge": "📝 Notes",
        "type": "notes",
        "icon": "🔌",
        "domain": "10. Personal Quick Notes (Gists)"
    },
    {
        "id": "notes_03_SQL_Server_Quick_Notes",
        "filename": "notes/03_SQL_Server_Quick_Notes.md",
        "title": "SQL Server, Statistics & Indexes",
        "badge": "📝 Notes",
        "type": "notes",
        "icon": "🗄️",
        "domain": "10. Personal Quick Notes (Gists)"
    },
    {
        "id": "notes_04_Angular_Quick_Notes",
        "filename": "notes/04_Angular_Quick_Notes.md",
        "title": "Angular Directives & Async RxJS",
        "badge": "📝 Notes",
        "type": "notes",
        "icon": "🅰️",
        "domain": "10. Personal Quick Notes (Gists)"
    },
    {
        "id": "notes_05_Coding_Practice_DSA_Guide",
        "filename": "notes/05_Coding_Practice_DSA_Guide.md",
        "title": "Coding Practice & DSA Patterns (C#)",
        "badge": "📝 Notes",
        "type": "notes",
        "icon": "💻",
        "domain": "10. Personal Quick Notes (Gists)"
    },
    {
        "id": "notes_06_System_Architecture_SDLC_Notes",
        "filename": "notes/06_System_Architecture_SDLC_Notes.md",
        "title": "System Architecture & SDLC",
        "badge": "📝 Notes",
        "type": "notes",
        "icon": "🏗️",
        "domain": "10. Personal Quick Notes (Gists)"
    }
]

SECTION_KEY_MAP = [
    ('oneLine', ('⚡ One-line answer',)),
    ('spokenAnswer', ('🗣️ Spoken answer (30–45 seconds)', '🗣️ Spoken answer')),
    ('termsRaw', ('🎯 Terms the interviewer listens for',)),
    ('memoryHook', ('🧠 Memory hook',)),
    ('code', ('💻 Code',)),
    ('followUp', ('⚠️ Likely follow-up',)),
    ('comparison', ('📊 Quick comparison',)),
    ('underTheHood', ('🔬 Under the hood (optional)', '🔬 Under the hood')),
]


def _parse_heading(raw_heading):
    """Split a question heading into (q_code, asked_from_heading, question_text)."""
    clean = raw_heading.strip()
    m = re.match(r'^((?:Q?\d+[A-Za-z]?)(?:\.\d+)?)\s*(?:\(([^)]+)\))?\s*[:\-–]?\s+(.+)$', clean)
    if m:
        q_code = m.group(1).strip()
        asked_in_heading = (m.group(2) or '').strip()
        q_text = m.group(3).strip()
        if len(q_text) >= 2 and q_text[0] == '"' and q_text[-1] == '"':
            q_text = q_text[1:-1].strip()
        return q_code, asked_in_heading, q_text
    return '', '', clean


def _parse_terms(terms_raw):
    """Parse bulleted interviewer terms into [{term, gloss, star}]."""
    terms = []
    for line in (terms_raw or '').splitlines():
        s = line.strip()
        if not s.startswith('-'):
            continue
        is_star = '⭐' in s
        body = re.sub(r'^-\s*(?:⭐\s*)?', '', s).strip()
        m = re.match(r'^\*\*(.+?)\*\*\s*(?:[—:\-–]+)?\s*(.*)$', body)
        if m:
            term = m.group(1).strip().rstrip(':')
            gloss = m.group(2).strip()
        else:
            parts = re.split(r'\s*[—:]\s*', body, maxsplit=1)
            term = parts[0].strip('* ').strip()
            gloss = parts[1].strip() if len(parts) > 1 else ''
        if term:
            terms.append({'term': term, 'gloss': gloss, 'star': is_star})
    return terms


def _extract_sections(body):
    """Split a Q&A card markdown body into structured fields."""
    header_lookup = {}
    for field, labels in SECTION_KEY_MAP:
        for lbl in labels:
            header_lookup[lbl] = field

    escaped = '|'.join(re.escape(lbl) for lbl in header_lookup)
    pattern = re.compile(rf'(?m)^(?:[-*]\s*)?\*\*({escaped})\*\*\s*$')
    matches = list(pattern.finditer(body))

    sections = {}
    for i, m in enumerate(matches):
        field = header_lookup[m.group(1)]
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[start:end].strip()
        chunk = re.sub(r'(?:\n---\s*)+$', '', chunk).strip()
        sections[field] = chunk
    return sections


def extract_basic_flash_cards(manifest_items, workspace_dir):
    """Extract structured Q&A flashcards from all Basic and Indian Hitlist modules."""
    cards = []
    seen_ids = set()

    for item in manifest_items:
        is_basic = item.get('type') == 'basic'
        is_hitlist = 'Indian Hitlist' in item.get('badge', '')
        if not (is_basic or is_hitlist):
            continue
        category = 'basic' if is_basic else 'hitlist'

        md_path = os.path.join(workspace_dir, item['filename'])
        if not os.path.exists(md_path):
            continue
        with open(md_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Detect whether questions are H2 (## ) or H3 (### )
        has_h3_questions = bool(re.search(r'(?m)^### Q\d+', content)) and not bool(re.search(r'(?m)^## Q\d+', content))
        split_pat = r'(?m)^### ' if has_h3_questions else r'(?m)^## '
        id_prefix = 'q' if has_h3_questions else 'sec'

        raw_sections = re.split(split_pat, content)[1:]
        card_num = 0
        for sec_idx, raw_sec in enumerate(raw_sections, 1):
            if has_h3_questions:
                raw_sec = re.split(r'(?m)^## ', raw_sec, maxsplit=1)[0]
            if 'One-line answer' not in raw_sec and 'Spoken answer' not in raw_sec:
                continue

            lines = raw_sec.splitlines()
            raw_heading = lines[0].strip()
            body = '\n'.join(lines[1:])

            asked_match = re.search(r'(?m)^\*Commonly asked at:\s*(.+?)\*\s*$', body)
            asked_at = asked_match.group(1).strip() if asked_match else ''

            sections = _extract_sections(body)
            q_code, asked_from_heading, question = _parse_heading(raw_heading)
            if not asked_at and asked_from_heading:
                asked_at = asked_from_heading

            card_num += 1
            base_id = f"{item['id']}::{q_code or card_num}"
            card_id = base_id if base_id not in seen_ids else f"{base_id}-{card_num}"
            seen_ids.add(card_id)

            cards.append({
                'id': card_id,
                'moduleId': item['id'],
                'moduleTitle': item['title'],
                'moduleIcon': item['icon'],
                'category': category,
                'indexInModule': card_num,
                'headingId': f'{id_prefix}-{sec_idx}',
                'qCode': q_code or f'Q{card_num}',
                'question': question,
                'askedAt': asked_at,
                'oneLine': sections.get('oneLine', ''),
                'spokenAnswer': sections.get('spokenAnswer', ''),
                'memoryHook': sections.get('memoryHook', ''),
                'terms': _parse_terms(sections.get('termsRaw', '')),
                'code': sections.get('code', ''),
                'followUp': sections.get('followUp', ''),
                'comparison': sections.get('comparison', ''),
                'underTheHood': sections.get('underTheHood', ''),
            })
    return cards


def build():
    if not os.path.exists(TEMPLATE_FILE):
        print(f'Error: Template {TEMPLATE_FILE} not found!')
        sys.exit(1)

    with open(TEMPLATE_FILE, 'r', encoding='utf-8') as f:
        template = f.read()

    docs_data = []
    for item in manifest:
        md_path = os.path.join(WORKSPACE_DIR, item['filename'])
        if not os.path.exists(md_path):
            print(f'Warning: {md_path} does not exist!')
            content = ''
        else:
            with open(md_path, 'r', encoding='utf-8') as f_md:
                content = f_md.read()
        doc = dict(item)
        doc['content'] = content
        docs_data.append(doc)

    flash_cards = extract_basic_flash_cards(manifest, WORKSPACE_DIR)

    json_raw = json.dumps(docs_data, ensure_ascii=False)
    # Strictly escape '<' and '>' so that no HTML tag (especially </script>) can trigger the HTML parser
    json_safe = json_raw.replace('<', r'\u003c').replace('>', r'\u003e')

    cards_raw = json.dumps(flash_cards, ensure_ascii=False)
    cards_safe = cards_raw.replace('<', r'\u003c').replace('>', r'\u003e')

    placeholder = '<!-- DOCS_DATA_PLACEHOLDER -->'
    if placeholder not in template:
        print(f'Error: {placeholder} not found in template!')
        sys.exit(1)

    cards_placeholder = '<!-- FLASH_CARDS_PLACEHOLDER -->'
    if cards_placeholder not in template:
        print(f'Error: {cards_placeholder} not found in template!')
        sys.exit(1)

    rendered_html = template.replace(placeholder, json_safe).replace(cards_placeholder, cards_safe)

    with open(PORTAL_FILE, 'w', encoding='utf-8') as f:
        f.write(rendered_html)

    with open(INDEX_FILE, 'w', encoding='utf-8') as f:
        f.write(rendered_html)

    print(f'Successfully generated {PORTAL_FILE} and {INDEX_FILE} ({len(rendered_html):,} bytes, {len(docs_data)} documents, {len(flash_cards)} flash cards).')

if __name__ == '__main__':
    build()
