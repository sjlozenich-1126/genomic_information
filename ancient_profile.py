# Location: C:\Users\shane\genomic data\ancient_profile.py

ANCIENT_DATA = {
    "archaic_hominin": {
        "neanderthal": {
            "percentage": 1.98,
            "variants_found": 42,
            "total_variants_tested": 4454,
            "traits": ["Optimized sprint performance (3/10 variants)", "Reduced likelihood of stretch marks", "Altered mosquito bite inflammatory response"]
        },
        "denisovan": {
            "percentage": 0.10,
            "regional_alignment": "Standard West Eurasian baseline"
        }
    },
    "deep_lineages": {
        "paternal": {
            "macro_haplogroup": "R1b-M269",
            "detected_subclade": "R1b1a1b1a1a1c1a2 (DF96 / S1809)",
            "historical_affinities": [
                {"name": "Clan Wallace", "genetic_distance": 1},
                {"name": "House of Green of Greens", "genetic_distance": 0},
                {"name": "Saxe-Coburg-Gotha / Windsor Patrilineal", "genetic_distance": 1}
            ]
        },
        "maternal": {
            "macro_haplogroup": "U5b",
            "detected_subclade": "U5b1i / H2a2a1 (Sequence Split)",
            "historical_affinities": [
                {"name": "French & Bourbon Nobility", "association": "Direct maternal match"},
                {"name": "Early Bronze Age Unetice Culture Core", "association": "H2a2a1 / 16129 transition alignment"}
            ]
        }
    },
    "admixture_models": {
        "global_proportions": {
            "European": 38.5,
            "South Asian": 32.4,
            "East Asian": 11.2,
            "African": 9.2,
            "Native American / Amerindian": 8.8
        },
        "ancient_co_origins": {
            "Unetice_Core": {"Unetice_Culture": 95.18, "South_Amerindian_Kaweskar": 4.82},
            "Celtic_Core": {"Gaul_Bohemia": 93.28, "South_Amerindian_Kaweskar": 6.72, "genetic_fit": 2.253}
        }
    }
}

def display_ancient_profile():
    print("=========================================================")
    print("         DEEP-TIME GENOMIC ARTIFACT MATRIX               ")
    print("=========================================================\n")
    
    # 1. Archaic Hominin Layer
    hominin = ANCIENT_DATA["archaic_hominin"]
    print(f"🧬 [LAYER 1: ARCHAIC HOMININ INTROGRESSION]")
    print(f"   • Neanderthal: {hominin['neanderthal']['percentage']}% ({hominin['neanderthal']['variants_found']}/{hominin['neanderthal']['total_variants_tested']} variants)")
    print(f"     Inherited Phenotypes: {', '.join(hominin['neanderthal']['traits'])}")
    print(f"   • Denisovan: {hominin['denisovan']['percentage']}% ({hominin['denisovan']['regional_alignment']})\n")
    
    # 2. Lineage Anchors
    lineages = ANCIENT_DATA["deep_lineages"]
    print(f"👑 [LAYER 2: UNIFIED HAPLOGROUP ANCHORS]")
    print(f"   • Paternal Y-DNA: {lineages['paternal']['detected_subclade']}")
    for aff in lineages['paternal']['historical_affinities']:
        print(f"     - Affinity: {aff['name']} (Distance Δ: {aff['genetic_distance']})")
        
    print(f"   • Maternal mtDNA: {lineages['maternal']['detected_subclade']}")
    for aff in lineages['maternal']['historical_affinities']:
        print(f"     - Horizon: {aff['name']} ({aff['association']})")
    print()
    
    # 3. Structural Modeling
    models = ANCIENT_DATA["admixture_models"]
    print(f"🗺️ [LAYER 3: STRUCTURAL COMPONENT BALANCING]")
    print("   • Global Admixture Vectors:")
    for comp, pct in models["global_proportions"].items():
        print(f"     - {comp}: {pct}%")
    print("\n   • Core Ancient Dual-Origin Pairs:")
    celtic = models["ancient_co_origins"]["Celtic_Core"]
    print(f"     - Celtic Core Fit [{celtic['genetic_fit']}]: {celtic['Gaul_Bohemia']}% Gaul / {celtic['South_Amerindian_Kaweskar']}% Kaweskar Proxy")
    print("-" * 57)

if __name__ == "__main__":
    display_ancient_profile()
    