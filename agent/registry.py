import json
from pathlib import Path


class SkillRegistry:
    def __init__(self, skills_dir="skills"):
        self.skills_dir = Path(skills_dir)
        self.skills = self._load_skills()

    def _load_skills(self):
        skills = []

        if not self.skills_dir.exists():
            return skills

        for manifest in self.skills_dir.glob("*/skill.json"):
            try:
                data = json.loads(
                    manifest.read_text(encoding="utf-8")
                )

                data["_path"] = str(manifest.parent)

                skills.append(data)

            except Exception as exc:
                print(
                    f"Warning: could not load {manifest}: {exc}"
                )

        return skills

    def all(self):
        return self.skills
