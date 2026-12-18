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


def most_expensive(items):
    pairs = [(item["name"], int(item["buy"])) for item in items if item["buy"] != "NA"]
    return top(pairs)


def main():
    items = load()
    print("1. Biggest categories")
    for name, count in top(list(categories(items).items())):
        print(f"   {name:<20}{count:>8,}")

    print("\n2. Most expensive (buy)")
    for name, price in most_expensive(items):
        print(f"   {name:<28}{price:>12,}")


main()