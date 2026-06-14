import os
import gzip
import sys

# Define system paths
data_dir = r"C:\Users\shane\genomic data"
output_dir = r"C:\Users\shane\genomic data\trimmed_output"
os.makedirs(output_dir, exist_ok=True)

# Define the exact Illumina adapter fragment discovered in your log file
ADAPTER_SEQ = "GTCGAGGCTGATCAGCGGGTTTAAACGGGCCCTC"
ADAPTER_LEN = len(ADAPTER_SEQ)

# Gather and pair the files based on your directory dump layout
files = sorted([f for f in os.listdir(data_dir) if f.endswith('.fastq.gz')])
pairs = {}

for f in files:
    # Reconstruct pair logic from the standardized naming architecture
    base = f.replace('_1.fastq.gz', '').replace('_2.fastq.gz', '').replace(' 1.fastq.gz', '').replace(' 2.fastq.gz', '')
    if '1.fastq.gz' in f or '_1.' in f:
        pairs.setdefault(base, {})['R1'] = f
    elif '2.fastq.gz' in f or '_2.' in f:
        pairs.setdefault(base, {})['R2'] = f

print(f"🧬 Initializing batch trimming matrix... Found {len(pairs)} complete paired-end libraries.")
print("🚀 Commencing streaming adapter excision...\n")

for base, pair in pairs.items():
    if 'R1' not in pair or 'R2' not in pair:
        print(f"⚠️ Skipping incomplete pair set: {base}")
        continue
        
    r1_in = os.path.join(data_dir, pair['R1'])
    r2_in = os.path.join(data_dir, pair['R2'])
    
    r1_out = os.path.join(output_dir, pair['R1'].replace('.fastq.gz', '_trimmed.fastq.gz'))
    r2_out = os.path.join(output_dir, pair['R2'].replace('.fastq.gz', '_trimmed.fastq.gz'))
    
    print(f"✂️ Processing Library Target: {os.path.basename(base)}")
    
    processed_count = 0
    trimmed_count = 0
    
    with gzip.open(r1_in, 'rt') as f1_in, gzip.open(r2_in, 'rt') as f2_in, \
         gzip.open(r1_out, 'wt') as f1_out, gzip.open(r2_out, 'wt') as f2_out:
         
        while True:
            # Read the 4-line blocks for both forward and reverse streams simultaneously
            r1_header = f1_in.readline()
            if not r1_header: break
            r1_seq = f1_in.readline().strip()
            r1_plus = f1_in.readline()
            r1_qual = f1_in.readline().strip()
            
            r2_header = f2_in.readline()
            r2_seq = f2_in.readline().strip()
            r2_plus = f2_in.readline()
            r2_qual = f2_in.readline().strip()
            
            processed_count += 1
            
            # Check for and excise adapter contamination in Read 1
            adapter_pos_r1 = r1_seq.find(ADAPTER_SEQ[:12]) # Scan for a 12-base anchor match
            if adapter_pos_r1 != -1:
                r1_seq = r1_seq[:adapter_pos_r1]
                r1_qual = r1_qual[:adapter_pos_r1]
                trimmed_count += 1
                
            # Check for and excise adapter contamination in Read 2
            adapter_pos_r2 = r2_seq.find(ADAPTER_SEQ[:12])
            if adapter_pos_r2 != -1:
                r2_seq = r2_seq[:adapter_pos_r2]
                r2_qual = r2_qual[:adapter_pos_r2]
            
            # Basic paleogenomic length filter: discard fragments degraded below 25bp
            if len(r1_seq) >= 25 and len(r2_seq) >= 25:
                f1_out.write(f"{r1_header.strip()}\n{r1_seq}\n{r1_plus.strip()}\n{r1_qual}\n")
                f2_out.write(f"{r2_header.strip()}\n{r2_seq}\n{r2_plus.strip()}\n{r2_qual}\n")
                
            if processed_count % 100000 == 0:
                sys.stdout.write(f"\r   Scanned {processed_count:,} reads... Excised adapters from {trimmed_count:,} fragments.")
                sys.stdout.flush()
                
    print(f"\n   ✅ Optimization complete. Saved to: {output_dir}\n")

print("🏁 All 24 data tracking volumes have been structurally purified and written back to disk storage.")
