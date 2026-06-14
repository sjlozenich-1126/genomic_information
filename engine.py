# Location: src/bin/engine.py
import numpy as np
from typing import Dict, Any, List

class StratigraphicAlignmentEngine:
    """
    Demopocrisy Procedural Analysis Module
    Computes genetic distance shifts and optimizes multi-era ancestral modeling.
    """
    def __init__(self, genetic_diversity_index: float):
        self.he = genetic_diversity_index
        self.era_weights: Dict[str, Dict[str, float]] = {}

    def register_era_model(self, era: str, components: Dict[str, float], fit: float) -> None:
        """Registers population components and genetic fit for a specific historical horizon."""
        self.era_weights[era] = {
            "components": components,
            "fit": fit,
            "complexity_coefficient": round(fit * (1 + self.he), 4)
        }

    def compute_stratigraphic_drift(self, era_a: str, era_b: str) -> float:
        """Calculates the Euclidean displacement between two historical horizons."""
        if era_a not in self.era_weights or era_b not in self.era_weights:
            raise ValueError("Target stratigraphic eras not initialized.")
            
        comp_a = self.era_weights[era_a]["components"]
        comp_b = self.era_weights[era_b]["components"]
        
        # Gather all unique shared and unshared ancestral populations across both eras
        all_keys = set(comp_a.keys()).union(set(comp_b.keys()))
        
        vector_a = np.array([comp_a.get(k, 0.0) for k in all_keys])
        vector_b = np.array([comp_b.get(k, 0.0) for k in all_keys])
        
        # Standard Euclidean distance calculation
        return float(np.linalg.norm(vector_a - vector_b))

# Execute processing routine if run directly
if __name__ == "__main__":
    # Initialize engine with baseline genetic profile diversity metrics
    engine = StratigraphicAlignmentEngine(genetic_diversity_index=0.718)

    # Seed Bronze Age Stratum
    engine.register_era_model(
        era="Bronze_Age",
        components={"European_Farmer": 38.4, "Central_Steppe": 23.2, "Anatolian": 15.0, "Caucasian": 9.6, "Amerindian_Proxy": 6.4},
        fit=1.749
    )

    # Seed Middle Ages Stratum
    engine.register_era_model(
        era="Middle_Ages",
        components={"Insular_Celt": 30.6, "Iberian": 17.6, "Germanic": 15.8, "Amerindian_Proxy": 6.2, "European_Jew": 5.8},
        fit=0.767
    )

    # Compute systemic distance drift through time
    drift = engine.compute_stratigraphic_drift("Bronze_Age", "Middle_Ages")
    print(f"Stratigraphic Drift Coordinate Vector: {drift:.4f}")
    