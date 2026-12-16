import json
import os
import re
import sys
import unittest

WORKSPACE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(WORKSPACE_DIR, 'scripts'))

import build_portal


class TestFlashExtractor(unittest.TestCase):
    def test_extracts_all_seven_basic_and_indian_hitlist_modules(self):
        cards = build_portal.extract_basic_flash_cards(build_portal.manifest, WORKSPACE_DIR)
        modules = {c['moduleId'] for c in cards}
        expected_modules = {
            '01_DotNet_Core_Basic_Interview',
            '01_DotNet_Core_Deep_Dive',
            '02_SQL_Server_Basic_Interview',
            '03_Angular_Signals_Basic_Interview',
            '04_Microservices_Basic_Interview',
            '05_Concurrency_Locks_Basic_Interview',
            '06_Security_DevOps_Basic_Interview',
            '07_Real_Forum_Questions_Basic_Interview',
            '08_Real_Forum_Questions_DotNet_SQL_India',
        }
        self.assertEqual(modules, expected_modules)
        self.assertEqual(len(cards), 272)
        self.assertEqual(sum(1 for c in cards if c['category'] == 'basic'), 188)
        self.assertEqual(sum(1 for c in cards if c['category'] == 'hitlist'), 84)

    def test_every_card_has_core_memory_fields_and_terms(self):
        cards = build_portal.extract_basic_flash_cards(build_portal.manifest, WORKSPACE_DIR)
        seen_ids = set()
        for card in cards:
            self.assertTrue(card['id'], f"Missing id in {card}")
            self.assertNotIn(card['id'], seen_ids, f"Duplicate card id: {card['id']}")
            seen_ids.add(card['id'])
            self.assertTrue(card['question'], f"Missing question in {card['id']}")
            self.assertTrue(card['oneLine'], f"Missing oneLine in {card['id']}")
            self.assertTrue(card['spokenAnswer'], f"Missing spokenAnswer in {card['id']}")
            self.assertTrue(card['memoryHook'], f"Missing memoryHook in {card['id']}")
            self.assertTrue(len(card['terms']) >= 1, f"Missing terms in {card['id']}")
            self.assertTrue(any(t['star'] for t in card['terms']), f"No star term in {card['id']}")
            self.assertRegex(card['headingId'], r'^(?:sec|q)-\d+$')

    def test_heading_id_accounts_for_non_question_h2s_and_h3_hitlist(self):
        cards = build_portal.extract_basic_flash_cards(build_portal.manifest, WORKSPACE_DIR)
        ang_q1 = next(c for c in cards if c['moduleId'] == '03_Angular_Signals_Basic_Interview')
        self.assertEqual(ang_q1['headingId'], 'sec-2')
        forum_q1 = next(c for c in cards if c['moduleId'] == '07_Real_Forum_Questions_Basic_Interview')
        self.assertEqual(forum_q1['headingId'], 'sec-3')
        india_q1 = next(c for c in cards if c['moduleId'] == '08_Real_Forum_Questions_DotNet_SQL_India')
        self.assertEqual(india_q1['headingId'], 'q-1')
        self.assertIn('Morgan Stanley', india_q1['askedAt'])

    def test_built_html_embeds_valid_docs_and_flash_cards(self):
        for fname in ('Study_Portal.html', 'index.html'):
            fpath = os.path.join(WORKSPACE_DIR, fname)
            self.assertTrue(os.path.exists(fpath), f"Missing {fname}")
            with open(fpath, 'r', encoding='utf-8') as f:
                html = f.read()
            self.assertNotIn('<!-- DOCS_DATA_PLACEHOLDER -->', html)
            self.assertNotIn('<!-- FLASH_CARDS_PLACEHOLDER -->', html)

            m_docs = re.search(r'<script id="docsData" type="application/json">\s*(.*?)\s*</script>', html, re.S)
            self.assertIsNotNone(m_docs, f"Missing docsData in {fname}")
            docs = json.loads(m_docs.group(1))
            self.assertEqual(len(docs), len(build_portal.manifest))

            m_cards = re.search(r'<script id="flashCardsData" type="application/json">\s*(.*?)\s*</script>', html, re.S)
            self.assertIsNotNone(m_cards, f"Missing flashCardsData in {fname}")
            cards = json.loads(m_cards.group(1))
            self.assertEqual(len(cards), 272)


if __name__ == '__main__':
    unittest.main()
