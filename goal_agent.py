class GoalBasedAgent:
    
    def generate_goals(self, comments):
        goals = set()

        goals.add("sentiment")
        goals.add("topics")
        goals.add("toxicity")
        goals.add("spam")

        if len(comments) > 20:
            goals.add("trend_analysis")

        return list(goals)
