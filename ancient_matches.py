# Location: C:\Users\shane\genomic data\ancient_matches.py
import sys

# Comprehensive repository of verified archaeological sample alignments
ARCHAEOLOGICAL_SAMPLES = [
    {
        "sample_id": "6812",
        "name": "The Eboracum Gladiator",
        "site": "Driffield Terrace, York, UK",
        "era": "Roman Britain (~320 CE)",
        "paternal_y": "J2b-L283 (Balkan-Adriatic Core)",
        "maternal_mt": "Unknown",
        "genetic_distance": 1.2,
        "context": "High-status soldier or gladiator of Balkan/Adriatic origin stationed on Britain's northern frontier."
    },
    {
        "sample_id": "STR_310",
        "name": "The Straubing Elite Burial",
        "site": "Bavaria, Germany",
        "era": "Migration Period (~500 CE)",
        "paternal_y": "J2b-L283",
        "maternal_mt": "Unknown",
        "genetic_distance": 1.8,
        "context": "High-status Germanic frontier burial along the old Roman Limes."
    },
    {
        "sample_id": "I15049",
        "name": "La Tene Iron Age Warrior",
        "site": "Radovesice, Bohemia (Czech Republic)",
        "era": "Iron Age Boii Tribe",
        "paternal_y": "R1a-Subclade",
        "maternal_mt": "Unknown",
        "genetic_distance": 14.0,
        "context": "Classical Celtic/Gaulish tribal individual from the core European La Tène horizon."
    },
    {
        "sample_id": "1H14",
        "name": "Mont-Aimé Neolithic Matrix",
        "site": "Marne, France",
        "era": "Late Neolithic (~3334 BCE)",
        "paternal_y": "N/A",
        "maternal_mt": "H (Basal)",
        "genetic_distance": 0.0,
        "context": "Foundational community vault individual representing early Western European ancestral farmers."
    },
    {
        "sample_id": "2H06",
        "name": "Mont-Aimé Bronze Transition",
        "site": "Marne, France",
        "era": "Late Neolithic (~3344 BCE)",
        "paternal_y": "N/A",
        "maternal_mt": "H2a2a1",
        "genetic_distance": 0.0,
        "context": "Exact maternal clade intersection with early Bronze Age transition networks of Central Europe."
    },
    {
        "sample_id": "3DT16",
        "name": "Imperial British Frontier Sample",
        "site": "United Kingdom",
        "era": "Roman-Era Britain (~100 CE)",
        "paternal_y": "R1b1a1b1a1a1c1a2 (DF96 / S1809)",
        "maternal_mt": "Mixed Horizon",
        "genetic_distance": 1.1,
        "context": "Tracks the early expansion of North Sea Germanic signatures into maritime Britain."
    },
    {
        "sample_id": "BelaIII",
        "name": "King Béla III",
        "site": "Arpad Dynasty Royal Vault, Hungary",
        "era": "Medieval Europe",
        "paternal_y": "R1a1a1b2a2a1",
        "maternal_mt": "Unknown",
        "genetic_distance": 14.0,
        "context": "Verified royal burial of the High Medieval Hungarian monarchy."
    }
]

def run_archeo_engine():
    print("=========================================================")
    print("       ARCHAEOLOGICAL ALIGNMENT SEARCH ENGINE            ")
    print("=========================================================\n")
    print(f"Total Loaded Ancient Data Anchors: {len(ARCHAEOLOGICAL_SAMPLES)}")
    print("Available Search Parameters: Enter a Sample ID, Era (e.g., 'Roman'), or Haplogroup (e.g., 'J2b')")
    print("Type 'ALL' to print the full inventory, or 'EXIT' to quit.\n")
    
    while True:
        query = input("Enter search query: ").strip().lower()
        
        if query == 'exit':
            print("Closing engine pipeline.")
            break
        if not query:
            continue
            
        matches = []
        for sample in ARCHAEOLOGICAL_SAMPLES:
            if (query == 'all' or 
                query in sample['sample_id'].lower() or 
                query in sample['name'].lower() or 
                query in sample['era'].lower() or 
                query in sample['paternal_y'].lower() or 
                query in sample['maternal_mt'].lower()):
                matches.append(sample)
                
        if not matches:
            print(f"❌ No ancient genetic coordinates match '{query}'. Try another marker.\n")
            continue
            
        print(f"\nFound {len(matches)} Matching Ancient Samples:\n")
        for m in matches:
            print(f"🏛️ [{m['name']}] — Sample ID: {m['sample_id']}")
            print(f"   Chronological Era: {m['era']}")
            print(f"   Geographic Site:   {m['site']}")
            print(f"   Lineage Profile:   Y-DNA: {m['paternal_y']} | mtDNA: {m['maternal_mt']}")
            print(f"   Genetic Proximity: Distance Delta (Δ): {m['genetic_distance']}")
            print(f"   Systemic Context:  {m['context']}")
            print("-" * 55)
        print()

if __name__ == "__main__":
    run_archeo_engine()
    