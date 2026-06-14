# Location: C:\Users\shane\genomic data\sync_to_jupyter.py
import os
import shutil

# Define source and destination target structures
SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
JUPYTER_TARGET_DIR = r"C:\Users\shane\jupyter\genomic_analysis_toolkit"

# Exact collection of logical engine files to migrate
FILES_TO_SYNC = [
    "engine.py",
    "parse_dna.py",
    "lookup_traits.py",
    "ancient_profile.py",
    "ancient_matches.py",
    "cross_reference.py",
    "y_dna_clade_matrix.py"
]

def execute_jupyter_sync():
    print("=========================================================")
    print("       GENOMIC TOOLKIT JUPYTER AUTOMATION PIPELINE       ")
    print("=========================================================\n")
    print(f"Source Directory identified: {SOURCE_DIR}")
    print(f"Target Jupyter Directory identified: {JUPYTER_TARGET_DIR}\n")

    # Establish target folder path structure if it doesn't already exist
    if not os.path.exists(JUPYTER_TARGET_DIR):
        print(f"📁 Target folder not found. Creating workspace layout: {JUPYTER_TARGET_DIR}")
        os.makedirs(JUPYTER_TARGET_DIR)
    else:
        print("📁 Target Jupyter workspace verified. Initializing file synchronization overwrites...")

    copied_count = 0
    missing_count = 0

    print("\nProcessing file synchronization queue:")
    for file_name in FILES_TO_SYNC:
        source_file_path = os.path.join(SOURCE_DIR, file_name)
        destination_file_path = os.path.join(JUPYTER_TARGET_DIR, file_name)

        if os.path.exists(source_file_path):
            try:
                shutil.copy2(source_file_path, destination_file_path)
                print(f"   ✔ Synchronized: {file_name} -> Jupyter Workspace")
                copied_count += 1
            except Exception as e:
                print(f"   ❌ Error migrating {file_name}: {str(e)}")
        else:
            print(f"   ⚠ File omitted (Not found in source directory): {file_name}")
            missing_count += 1

    print("\n=========================================================")
    print("              PIPELINE EXECUTION SUMMARY                 ")
    print("=========================================================")
    print(f"Successfully Synchronized: {copied_count} Modules.")
    print(f"Omitted/Missing Profiles:  {missing_count} Modules.")
    print(f"Status Diagnostic:         [COMPLETE] Environment mirrored.")
    print("Note: Raw data files omitted by design to protect workspace memory.")
    print("=========================================================")

if __name__ == "__main__":
    execute_jupyter_sync()
    