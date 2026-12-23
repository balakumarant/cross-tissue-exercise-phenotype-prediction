with open('data/aagmex/data.R', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if '@name PHENO' in l or '"PHENO"' in l:
        print(f"Around line {i+1}:")
        start = max(0, i-60)
        end = min(len(lines), i+15)
        for j in range(start, end):
            print(f"{j+1}: {lines[j].rstrip()}")
        break
