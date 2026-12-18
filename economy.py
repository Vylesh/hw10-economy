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


def average_sell(items):
    totals = {}
    counts = {}
    for item in items:
        if item["sell"] == "NA":
            continue
        c = item["category"]
        totals[c] = totals.get(c, 0) + int(item["sell"])
        counts[c] = counts.get(c, 0) + 1
    return {c: totals[c] / counts[c] for c in totals}


def the_rule(items):
    ratios = []
    for item in items:
        if item["buy"] != "NA" and item["sell"] != "NA" and int(item["sell"]) > 0:
            ratios.append(int(item["buy"]) / int(item["sell"]))
    exact = sum(1 for r in ratios if r == 4)
    return len(ratios), exact, min(ratios), max(ratios)


def not_for_sale(items):
    counts = {}
    for item in items:
        if item["buy"] == "NA":
            counts[item["category"]] = counts.get(item["category"], 0) + 1
    return counts


def main():
    items = load()
    print("=" * 44)
    print(f" ACNH ECONOMY REPORT   {len(items):,} items")
    print("=" * 44)

    print("\n1. Biggest categories")

    for name, count in top(list(categories(items).items())):
        print(f"   {name:<20}{count:>8,}")

    print("\n2. Most expensive (buy)")
    for name, price in most_expensive(items):
        print(f"   {name:<28}{price:>12,}")

    print("\n3. Average sell per category")
    avg = average_sell(items)
    best = max(avg, key=avg.get)
    worst = min(avg, key=avg.get)
    print(f"   Most:  {best:<20}{avg[best]:>10,.0f}")
    print(f"   Least: {worst:<20}{avg[worst]:>10,.0f}")

    print("\n4. The rule")
    total, exact, low, high = the_rule(items)
    print(f"   {exact:,} of {total:,} items: buy = 4 x sell")
    print(f"   buy/sell ranges from {low:.2f} to {high:.2f}")
    print("   Selling back gives only 25%, so buying and")
    print("   reselling can never make money.")

    print("\n5. Which category has the most items you cannot buy?")
    name, count = top(list(not_for_sale(items).items()), 1)[0]
    print(f"   {name}: {count:,} items")

    print("=" * 44)

main()
