import csv
 
 
def load(path="acnh_items.csv"):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
 
 
def top(pairs, n=5):
    return sorted(pairs, key=lambda p: p[1], reverse=True)[:n]
 
 
def categories(items):
    counts = {}
    for item in items:
        counts[item["category"]] = counts.get(item["category"], 0) + 1
    return counts
 
 
def main():
    items = load()
    print("1. Biggest categories")
    for name, count in top(list(categories(items).items())):
        print(f"   {name:<20}{count:>8,}")
 
 
main()