import math
from typing import Dict, List, Any

class TasteEngine:
    """
    Fliprr AI Taste Engine Simulator.
    Calculates dynamic ranking scores for a user's token feed based on historical swipe data.
    """

    def __init__(self, user_profile: Dict[str, Any]):
        self.tag_affinity = user_profile.get("tag_affinity", {})
        self.mcap_pref = user_profile.get("mcap_pref", 50000)
        self.dev_score_pref = user_profile.get("dev_score_pref", 70)

    def process_swipe(self, token_tags: List[str], action: str, dev_score: int, mcap: float):
        """
        Update the taste profile based on a new swipe action.
        """
        weight = 0
        if action == "SUPER_FLIP":
            weight = 3
        elif action == "FLIP_IN":
            weight = 2
        elif action == "LIKE":
            weight = 1
        elif action == "PASS":
            weight = -1

        # Adjust tag affinities
        for tag in token_tags:
            current = self.tag_affinity.get(tag, 0)
            self.tag_affinity[tag] = current + weight

        # Shift mcap preference slightly toward the flipped token if positive
        if weight > 0:
            self.mcap_pref = (self.mcap_pref * 0.9) + (mcap * 0.1)

    def rank_tokens(self, tokens: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Rank a batch of raw tokens based on the current taste profile.
        """
        for token in tokens:
            score = 0
            
            # 1. Tag Affinity Score
            for tag in token.get("tags", []):
                score += self.tag_affinity.get(tag, 0)
                
            # 2. Market Cap Similarity Penalty (Lower penalty is better)
            mcap_diff_ratio = abs(token.get("mcap", 0) - self.mcap_pref) / max(self.mcap_pref, 1)
            score -= (mcap_diff_ratio * 5)  # Arbitrary scaling factor
            
            # 3. Dev Score Preference
            dev_diff = abs(token.get("dev_score", 0) - self.dev_score_pref)
            score -= (dev_diff / 25)
            
            token["taste_score"] = score

        # Sort highest score first
        return sorted(tokens, key=lambda x: x["taste_score"], reverse=True)

if __name__ == "__main__":
    print("Initializing Fliprr Taste Engine Simulator...")
    # Mock usage
    profile = {
        "tag_affinity": {"Frog": 5, "Dog": -2, "AI": 10},
        "mcap_pref": 100000,
        "dev_score_pref": 80
    }
    engine = TasteEngine(profile)
    print("Engine initialized successfully.")
