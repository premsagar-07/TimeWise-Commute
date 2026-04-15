# Wait-or-Go AI

> We don’t optimize routes — we optimize timing.

## Problem
Commuters regularly face a practical timing decision: leave now or wait a few minutes.

Most navigation tools optimize route selection, but they do not directly answer this timing question with a clear recommendation.

## Solution
Wait-or-Go AI is a lightweight decision engine that compares present vs near-future commute conditions and returns one simple output:
- `LEAVE NOW`
- `WAIT 10 MIN`

It is built for decision support, not route optimization.

## How It Works
- Simulates travel time and ride price for `now` and `10 minutes later`
- Estimates short-term trend direction based on time-of-day behavior
- Calculates total cost using:
  - `cost = travel_time + price`
- Compares:
  - `cost_now` vs `cost_later`
- Chooses the lower-cost option and provides a reason

## Integration Potential
- The current version uses simulated data for speed and local testing
- It can be integrated with navigation and ride-booking platforms in production
- Live traffic and fare signals can replace simulated inputs without changing the core decision flow

## How to Run
```bash
python wait_or_go.py
```

## Output Example
```text
=== Should You Leave Now? ===
Route      : Home -> Office
Decision   : WAIT 10 MIN
Reason     : Conditions likely to improve
Cost       : now=204.99 | later=197.61
Confidence : 7.38
[Simulated Integration] Using maps & ride data
```

## Note
This is a hackathon prototype designed for fast, deterministic decision-making with simulated inputs.
