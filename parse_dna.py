# Location: C:\Users\shane\genomic data\parse_dna.py
import os
from collections import Counter

def analyze_raw_dna(file_path):
    if not os.path.exists(file_path):
        print(f"Error: Could not find {file_path} in this directory.")
        return

    print(f"Reading {file_path}... Processing genotypes.")
    chromosome_counts = Counter()
    genotype_counts = Counter()
    total_snps = 0

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            # Skip metadata headers
            if line.startswith('#') or line.startswith('RSID'):
                continue
            
            parts = line.strip().split('\t')
            if len(parts) >= 4:
                rsid, chromosome, position, genotype = parts[0], parts[1], parts[2], parts[3]
                
                total_snps += 1
                chromosome_counts[chromosome] += 1
                genotype_counts[genotype] += 1

    print("\n=== LOCAL GENOMIC ANALYSIS REPORT ===")
    print(f"Total SNPs Successfully Parsed: {total_snps:,}")
    
    print("\nMarker Density Per Chromosome:")
    for chrom in sorted(chromosome_counts.keys(), key=lambda x: int(x) if x.isdigit() else 99):
        print(f"  Chromosome {chrom}: {chromosome_counts[chrom]:,} SNPs")
        
    print("\nGenotype Allele Frequency Distribution (Top 5):")
    for geno, count in genotype_counts.most_common(5):
        percentage = (count / total_snps) * 100
        print(f"  Genotype [{geno}]: {count:,} ({percentage:.2f}%)")

if __name__ == "__main__":
    analyze_raw_dna("MyHeritage_raw_dna_data.txt")
    