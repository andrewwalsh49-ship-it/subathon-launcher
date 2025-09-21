import json


def apply_mass_gift_rules(r, count):
    rules = json.loads(r.get("mass_gift_rules") or "[]")
    effects = []
    total_added = 0
    current = int(r.get("subathon_timer") or 0)

    for i in range(1, count + 1):
        rule = next((r for r in rules if r["iteration"] == i), None)
        if rule:
            added = rule.get("time", 0)
            total_added += added
            if rule.get("effect"):
                effects.append({"iteration": i, "effect": rule["effect"]})
        else:
            default = int(r.get("sub_time") or 60)
            total_added += default

    r.set("subathon_timer", current + total_added)
    return total_added, effects
    
def apply_mass_gift_thresholds(r, count):
    """
    Applies time based on the highest matching threshold for a mass gift.
    """
    rules = json.loads(r.get("mass_gift_thresholds") or "[]")
    # Sort rules descending by threshold
    rules = sorted(rules, key=lambda x: -x["threshold"])

    matched = next((rule for rule in rules if count >= rule["threshold"]), None)

    if matched:
        current = int(r.get("subathon_timer") or 0)
        r.set("subathon_timer", current + matched["time"])
        return matched["time"]
    return 0
