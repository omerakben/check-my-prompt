import io
import json
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


class Skill(unittest.TestCase):
    def setUp(self):
        self.text = (build.SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_the_skill_passes_every_limit(self):
        self.assertEqual(build.problems(self.text), [])
        self.assertEqual(build.frontmatter(self.text)["name"], "check-my-prompt")

    def test_a_long_description_or_a_wrong_name_is_refused(self):
        long = self.text.replace("description: ", "description: " + "x" * 200, 1)
        self.assertTrue(build.problems(long))
        self.assertTrue(build.problems(self.text.replace("name: check-my-prompt", "name: Check My Prompt", 1)))

    def test_everything_built_is_committed_and_up_to_date(self):
        for path, data in build.outputs().items():
            self.assertEqual(path.read_bytes(), data, f"{path.name} is stale: run python3 build.py")

    def test_the_stamp_follows_the_text_and_the_version(self):
        self.assertNotEqual(build.stamp(self.text, "0.4.0"), build.stamp(self.text + " ", "0.4.0"))
        self.assertNotEqual(build.stamp(self.text, "0.4.0"), build.stamp(self.text, "0.4.1"))

    def test_each_zip_holds_what_its_assistant_expects(self):
        outputs = build.outputs()
        folder = zipfile.ZipFile(io.BytesIO(outputs[ROOT / "downloads" / "check-my-prompt.zip"])).namelist()
        flat = zipfile.ZipFile(io.BytesIO(outputs[ROOT / "downloads" / "check-my-prompt-copilot.zip"])).namelist()
        self.assertEqual(folder, ["check-my-prompt/LICENSE.md", "check-my-prompt/SKILL.md", "check-my-prompt/references/build-info.md"])
        self.assertEqual(flat, ["LICENSE.md", "SKILL.md", "references/build-info.md"])

    def test_the_licence_notice_travels_with_the_skill(self):
        notice = (build.SKILL / "LICENSE.md").read_text(encoding="utf-8")
        self.assertIn("Copyright (c) 2026 Omer Akben", notice)
        self.assertIn("Permission is hereby granted, free of charge", notice)

    def test_the_plugin_points_at_the_skill_and_only_markdown_ships_in_it(self):
        plugin = json.loads(build.PLUGIN.read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["skills"], ["./skills/check-my-prompt"])
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertEqual({p.suffix for p in build.SKILL.rglob("*") if p.is_file()}, {".md"})


if __name__ == "__main__":
    unittest.main()
