with open('data/aagmex/data.R', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if '"PHENO"' in l:
        print(f"Found PHENO at line {i+1}:")
        for prev in lines[max(0, i-45):i+5]:
            print(prev.rstrip())
