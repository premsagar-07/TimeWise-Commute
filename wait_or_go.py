import random
from datetime import datetime


def is_peak(dt):
    h = dt.hour + dt.minute / 60
    return (8 <= h < 10) or (17 <= h < 20)


def simulate_conditions(now):
    travel_time_now = random.uniform(20, 75)

    if is_peak(now):
        travel_time_later = travel_time_now * random.uniform(1.05, 1.20)
    else:
        travel_time_later = travel_time_now * random.uniform(0.85, 0.95)

    base_price = random.uniform(80, 150)
    surge = random.uniform(1.0, 2.0)

    price_now = base_price * surge
    price_later = price_now * random.uniform(0.8, 1.2)

    return travel_time_now, travel_time_later, price_now, price_later


def get_decision():
    now = datetime.now()
    travel_time_now, travel_time_later, price_now, price_later = simulate_conditions(now)

    cost_now = travel_time_now + price_now
    cost_later = travel_time_later + price_later

    if cost_now <= cost_later:
        decision = "LEAVE NOW"
        reason = "Conditions expected to worsen"
    else:
        decision = "WAIT 10 MIN"
        reason = "Conditions likely to improve"

    return {
        "decision": decision,
        "reason": reason,
        "travel_time_now": round(travel_time_now, 2),
        "travel_time_later": round(travel_time_later, 2),
        "price_now": round(price_now, 2),
        "price_later": round(price_later, 2),
        "cost_now": round(cost_now, 2),
        "cost_later": round(cost_later, 2),
    }


if __name__ == "__main__":
    source = input("Enter source (optional): ").strip() or "Current Location"
    destination = input("Enter destination (optional): ").strip() or "Destination"
    input("Press Enter to check commute decision...")

    print("\nAnalyzing traffic trends...")
    print("Comparing current vs future conditions...")

    result = get_decision()
    confidence = round(abs(result["cost_now"] - result["cost_later"]), 2)

    print("\n=== Should You Leave Now? ===")
    print(f"Route      : {source} -> {destination}")
    print(f"Decision   : {result['decision']}")
    print(f"Reason     : {result['reason']}")
    print(f"Cost       : now={result['cost_now']} | later={result['cost_later']}")
    print(f"Confidence : {confidence}")
    print("[Simulated Integration] Using maps & ride data")
