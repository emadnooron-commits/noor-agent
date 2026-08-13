import importlib.util
from pathlib import Path


class SkillExecutor:
    def execute(self, skill: dict, request: str) -> dict:
        skill_path = Path(skill["_path"])
        entrypoint = skill.get("entrypoint", "skill.py")
        entrypoint_path = skill_path / entrypoint

        if not entrypoint_path.exists():
            return {
                "status": "error",
                "error": f"Skill entrypoint not found: {entrypoint_path}"
            }

        try:
            module_name = f"noor_skill_{skill['name'].replace('-', '_')}"

            spec = importlib.util.spec_from_file_location(
                module_name,
                entrypoint_path
            )

            if spec is None or spec.loader is None:
                return {
                    "status": "error",
                    "error": "Could not load skill module."
                }

            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            if not hasattr(module, "run"):
                return {
                    "status": "error",
                    "error": "Skill must contain a run(request) function."
                }

            result = module.run(request)

            return {
                "status": "success",
                "skill": skill["name"],
                "result": result
            }

        except Exception as exc:
            return {
                "status": "error",
                "skill": skill.get("name"),
                "error": str(exc)
            }
