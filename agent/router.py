class SkillRouter:
    def __init__(self, registry):
        self.registry = registry

    def select(self, request: str):
        request_lower = request.lower()

        best_skill = None
        best_score = 0

        for skill in self.registry.all():
            keywords = skill.get("keywords", [])

            score = sum(
                1
                for keyword in keywords
                if keyword.lower() in request_lower
            )

            if score > best_score:
                best_score = score
                best_skill = skill

        return best_skill
