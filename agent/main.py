from agent.registry import SkillRegistry
from agent.router import SkillRouter
from agent.executor import SkillExecutor


class NoorAgent:
    def __init__(self, skills_dir="skills"):
        self.registry = SkillRegistry(skills_dir)
        self.router = SkillRouter(self.registry)
        self.executor = SkillExecutor()

    def run(self, request: str) -> dict:
        skill = self.router.select(request)

        if skill is None:
            return {
                "status": "no_skill_found",
                "request": request,
                "message": "No suitable skill was found."
            }

        execution = self.executor.execute(skill, request)

        return {
            "request": request,
            "selected_skill": skill["name"],
            "execution": execution
        }


if __name__ == "__main__":
    agent = NoorAgent()

    print("================================")
    print("       NOOR AGENT v1")
    print("================================")
    print("Type 'exit' to quit.\n")

    while True:
        request = input("NOOR Agent > ").strip()

        if request.lower() == "exit":
            break

        result = agent.run(request)

        print("\nRESULT:")
        print(result)
        print()
