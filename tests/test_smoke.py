#!/usr/bin/env python3
"""基础冒烟测试（纯逻辑，不需要开发板）。先在仓库根目录运行 `python tools/assemble.py`。"""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'app' / 'main.py'
if not APP.exists():
    raise SystemExit('请先运行 python tools/assemble.py')
spec = importlib.util.spec_from_file_location('study_cam_main', APP)
m = importlib.util.module_from_spec(spec)
sys.modules['study_cam_main'] = m
spec.loader.exec_module(m)


class SmokeTest(unittest.TestCase):
    def test_stages_and_themes(self):
        self.assertEqual(m.next_stage('primary'), 'junior')
        self.assertEqual(m.next_stage('junior'), 'senior')
        self.assertEqual(m.next_stage('senior'), 'primary')
        self.assertEqual(len(set(t['bg'] for t in m.THEMES.values())), 3)

    def test_prompts(self):
        for st in ('primary', 'junior', 'senior'):
            p = m.make_prompt(st)
            for key in ('学科：', '题目：', '思路：', '步骤：', '答案：', '小贴士：'):
                self.assertIn(key, p)

    def test_wake_and_commands(self):
        self.assertTrue(m.detect_wake('小果老师'))
        self.assertTrue(m.is_shoot_intent('这个题怎么写'))
        self.assertTrue(m.is_stop_short('停'))

    def test_split_and_pick(self):
        raw = '数量：3\n1. 计算：25 + 17 = ?\n2. 计算：63 - 28 = ?\n3. 应用题：小明分糖'
        qs = m.parse_split(raw)
        self.assertEqual(len(qs), 3)
        self.assertEqual(m.pick_index('第二题', 3), 1)
        self.assertEqual(m.pick_index('选2', 3), 1)

    def test_numbered_ocr_target(self):
        ocr = '1. 计算： $25 + 17 = ?$\n2. 计算：63 - 28 = ?\n3. 应用题：小明有 24 颗糖，平均分给 4 个小朋友'
        self.assertIn('25 + 17', m.pick_ocr_for_target(ocr, '计算：25 + 17 = ?', 0))
        self.assertIn('63 - 28', m.pick_ocr_for_target(ocr, '计算：63 - 28 = ?', 1))
        one_line = '1. 25+17=? 2. 63-28=? 3. 24颗糖平均分给4人'
        self.assertIn('63-28', m.pick_ocr_for_target(one_line, '63-28', 1))

    def test_parse_answer(self):
        raw = '学科：数学\n题目：计算 25+17\n思路：拆数字\n步骤：\n1. 先算个位\n2. 再算十位\n答案：42\n小贴士：满十进一'
        p = m.parse_answer(raw)
        self.assertEqual(p['subject'], '数学')
        self.assertEqual(p['answer'], '42')
        self.assertEqual(len(p['steps']), 2)

    def test_audio_settings(self):
        self.assertEqual([s[0] for s in m.SPEEDS], ['slow', 'normal', 'fast'])
        self.assertEqual(m.VOLUMES, [40, 70, 100])
        self.assertEqual(m.COUNTDOWNS, [3, 4, 5])


if __name__ == '__main__':
    unittest.main(verbosity=2)
