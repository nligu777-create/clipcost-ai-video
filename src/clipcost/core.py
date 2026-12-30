"""Core cost math. All prices are user-editable estimates, never official quotes."""
from dataclasses import dataclass, asdict
import math

# Example placeholder rates (USD/sec) so the tool runs out of the box.
# These are NOT official prices for any provider. Edit them to your plan.
EXAMPLE_RATES = {
    "budget": 0.05,
    "standard": 0.15,
    "premium": 0.40,
    "cinema": 0.80,
}
RESOLUTION_FACTOR = {"480p": 0.6, "720p": 1.0, "1080p": 1.8, "4k": 3.5}

@dataclass
class Estimate:
    shots: int
    seconds_per_shot: float
    rate_per_second: float
    resolution: str
    resolution_factor: float
    retakes_per_shot: float
    success_rate: float
    one_pass_cost: float
    expected_attempts_per_shot: float
    expected_total_cost: float
    expected_seconds_generated: float
    final_seconds: float
    cost_per_final_second: float
    def to_dict(self): return asdict(self)

def estimate(shots, seconds_per_shot, rate_per_second, resolution="720p",
             retakes_per_shot=0.0, success_rate=1.0, resolution_factor=None):
    if shots < 1: raise ValueError("shots must be >= 1")
    if seconds_per_shot <= 0: raise ValueError("seconds_per_shot must be > 0")
    if rate_per_second < 0: raise ValueError("rate_per_second must be >= 0")
    if retakes_per_shot < 0: raise ValueError("retakes_per_shot must be >= 0")
    if not (0 < success_rate <= 1): raise ValueError("success_rate must be in (0, 1]")
    key = str(resolution).lower()
    if resolution_factor is None:
        if key not in RESOLUTION_FACTOR:
            raise ValueError(f"unknown resolution {resolution!r}; pass resolution_factor")
        resolution_factor = RESOLUTION_FACTOR[key]
    if resolution_factor <= 0: raise ValueError("resolution_factor must be > 0")
    one_pass = shots * seconds_per_shot * rate_per_second * resolution_factor
    # Expected attempts: planned retakes, inflated by failure probability.
    attempts = (1.0 + retakes_per_shot) / success_rate
    total = one_pass * attempts
    final_seconds = shots * seconds_per_shot
    return Estimate(shots, seconds_per_shot, rate_per_second, key, resolution_factor,
                    retakes_per_shot, success_rate, round(one_pass,4), round(attempts,4),
                    round(total,4), round(final_seconds*attempts,2), final_seconds,
                    round(total/final_seconds,4) if final_seconds else 0)

def shots_for_budget(budget, seconds_per_shot, rate_per_second, resolution="720p",
                     retakes_per_shot=0.0, success_rate=1.0, resolution_factor=None):
    """How many whole shots fit in budget (inverse planning)."""
    if budget < 0: raise ValueError("budget must be >= 0")
    per = estimate(1, seconds_per_shot, rate_per_second, resolution,
                   retakes_per_shot, success_rate, resolution_factor).expected_total_cost
    if per <= 0: return math.inf
    return int(budget // per)

def compare(shots, seconds_per_shot, rates=None, **kw):
    rates = rates or EXAMPLE_RATES
    rows = []
    for name, rate in rates.items():
        e = estimate(shots, seconds_per_shot, rate, **kw)
        rows.append({"tier": name, "rate_per_second": rate,
                     "expected_total_cost": e.expected_total_cost,
                     "cost_per_final_second": e.cost_per_final_second})
    return sorted(rows, key=lambda r: r["expected_total_cost"])
