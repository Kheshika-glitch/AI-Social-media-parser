class UtilityBasedAgent:
    
    def optimize(self, results):

        utility_scores = {}
        final_results = {}

        for key, value in results.items():
            score = self.calculate_utility(key, value)
            utility_scores[key] = score

            if score >= 0.5:
                final_results[key] = value

        return final_results, utility_scores

    def calculate_utility(self, module, data):

        if module == "sentiment":
            return data.get("confidence", 0.7)

        if module == "toxicity":
            return 1 - data.get("toxicity_score", 0.5)

        if module == "topics":
            return len(data.get("topics", [])) / 10

        if module == "spam":
            return 1 - data.get("spam_ratio", 0.5)

        return 0.7
