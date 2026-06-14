# Location: C:\Users\shane\genomic data\lookup_traits.py
import os

# Define the target trait panel map
TRAIT_PANEL = {
    "rs1815739": {
        "gene": "ACTN3",
        "trait": "Muscle Fiber Composition / Power Performance",
        "meanings": {
            "CC": "RR Genotype: Presence of Alpha-Actinin-3 in fast-twitch fibers. Highly optimized for speed, power, and sprint performance.",
            "CT": "RX Genotype: Balanced profile. Mixed fast-twitch and slow-twitch muscle performance capabilities.",
            "TT": "XX Genotype: Complete deficiency of Alpha-Actinin-3. Optimized for long-distance muscular endurance and metabolic efficiency rather than explosive power."
        }
    },
    "rs762551": {
        "gene": "CYP1A2",
        "trait": "Caffeine Metabolism Clearance Rate",
        "meanings": {
            "AA": "AA Genotype: Ultra-fast caffeine metabolizer. Rapidly clears caffeine from the system, reducing systemic stimulant duration.",
            "AC": "AC Genotype: Slow caffeine metabolizer. Extended stimulant duration; caffeine impacts sleep architecture and cardiovascular responses longer.",
            "CC": "CC Genotype: Very slow caffeine metabolizer. Highly prolonged sensitivity to stimulants."
        }
    },
    "rs174537": {
        "gene": "FADS1",
        "trait": "Fatty Acid Desaturase / Plant Fat Conversion",
        "meanings": {
            "GG": "GG Genotype: Highly efficient conversion of plant-based omega-3/omega-6 into highly bioavailable EPA/DHA forms.",
            "GT": "GT Genotype: Intermediate conversion capability. Standard balance between plant fat synthesis and direct absorption.",
            "TT": "TT Genotype: Inefficient plant fat conversion. Minimal synthesis of EPA/DHA from plant sources; derives significantly higher metabolic benefit from direct marine-sourced lipids (fish oil/algae)."
        }
    },
    "rs9939609": {
        "gene": "FTO",
        "trait": "Satiety Signaling & Weight Management Response",
        "meanings": {
            "TT": "TT Genotype: Baseline/Protective profile. Standard satiety signaling and normal food reward responses.",
            "AT": "AT Genotype: Intermediate variant. Slightly altered appetite signaling and minor modifications to metabolic reward loops.",
            "AA": "AA Genotype: High-BMI association marker. Linked to slightly reduced baseline satiety signals, increased appetite markers, and higher food reward responsiveness."
        }
    },
    "rs12329760": {
        "gene": "TMPRSS2",
        "trait": "Cellular Serine Protease Activity (Viral Entry Link)",
        "meanings": {
            "CC": "CC Genotype: Standard baseline enzymatic activity levels across prostate and lung tissues.",
            "CT": "CT Genotype: Intermediate variant. Mildly modified cellular serine protease expression profile.",
            "TT": "TT Genotype: V160M Variant. Significantly reduced TMPRSS2 enzymatic activity, which statistically correlates with modified cellular vulnerability to certain cellular entry pathways (e.g., specific viral exposures)."
        }
    }
}

def scan_traits(file_path):
    if not os.path.exists(file_path):
        print(f"Error: Target raw data file '{file_path}' not found.")
        return

    print(f"Executing targeted scan on {file_path}...\n")
    results = {}

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or line.startswith('RSID'):
                continue
            
            parts = line.strip().split('\t')
            if len(parts) >= 4:
                rsid, genotype = parts[0], parts[3]
                
                if rsid in TRAIT_PANEL:
                    results[rsid] = genotype

    print("=========================================================")
    print("           TARGETED FUNCTIONAL TRAIT REPORT              ")
    print("=========================================================\n")

    for rsid, details in TRAIT_PANEL.items():
        user_geno = results.get(rsid, "--")
        
        # Handle flipped/reverse strand matches (e.g., GG instead of CC or AA instead of TT)
        meaning = details["meanings"].get(user_geno)
        if not meaning and user_geno != "--":
            # Check the reversed version for double stranded microarray symmetry
            reversed_geno = user_geno[::-1]
            meaning = details["meanings"].get(reversed_geno, "Genotype variation detected outside standard mapping model.")
        elif user_geno == "--":
            meaning = "Marker position omitted or not detected on this specific array layout."

        print(f"🧬 Marker: {rsid} | Gene: {details['gene']}")
        print(f"   Systemic System: {details['trait']}")
        print(f"   Detected Genotype: [{user_geno}]")
        print(f"   Biological Impact: {meaning}\n")
        print("-" * 57)

if __name__ == "__main__":
    scan_traits("MyHeritage_raw_dna_data.txt")
    