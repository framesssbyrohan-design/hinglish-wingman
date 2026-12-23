import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = {"setup", "profile", "opener", "reply", "results"}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class Package(unittest.TestCase):
    def test_marketplace_lists_the_plugin(self):
        plugin = json.loads(read(".claude-plugin/plugin.json"))
        market = json.loads(read(".claude-plugin/marketplace.json"))
        self.assertEqual([p["name"] for p in market["plugins"]], [plugin["name"]])

    def test_every_skill_has_matching_name_and_description(self):
        self.assertEqual({p.parent.name for p in ROOT.glob("skills/*/SKILL.md")}, SKILLS)
        for name in SKILLS:
            with self.subTest(name):
                head = read(f"skills/{name}/SKILL.md").split("---")[1]
                self.assertIn(f"name: {name}\n", head)
                self.assertRegex(head, r"description: \S.{40,}")

    def test_files_named_in_skills_exist(self):
        for path in ROOT.glob("skills/*/SKILL.md"):
            for ref in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", path.read_text(encoding="utf-8")):
                with self.subTest(f"{path.parent.name}: {ref}"):
                    self.assertTrue((ROOT / ref).is_file())

    def test_readme_lists_every_command(self):
        for name in SKILLS:
            self.assertIn(f"/wingman:{name}", read("README.md"))


if __name__ == "__main__":
    unittest.main()
