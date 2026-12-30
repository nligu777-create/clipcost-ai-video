import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from clipcost.core import estimate, shots_for_budget, compare
import pytest

def test_one_clean_pass():
    e = estimate(10, 5, 0.2, "720p", retakes_per_shot=0, success_rate=1)
    assert e.one_pass_cost == 10.0 and e.expected_total_cost == 10.0

def test_retakes_and_failures_multiply():
    e = estimate(10, 5, 0.2, "720p", retakes_per_shot=1, success_rate=0.5)
    assert e.expected_attempts_per_shot == 4.0
    assert e.expected_total_cost == 40.0

def test_resolution_factor():
    assert estimate(1,10,1,"1080p").expected_total_cost == 18.0
    assert estimate(1,10,1,"480p").expected_total_cost == 6.0

def test_budget_inverse():
    assert shots_for_budget(100, 5, 0.2, "720p", 0, 1) == 100
    assert shots_for_budget(0, 5, 0.2) == 0

def test_compare_sorted():
    rows = compare(5, 6, {"b":0.3,"a":0.1})
    assert [r["tier"] for r in rows] == ["a","b"]

def test_invalid_inputs():
    for kw in [dict(shots=0), dict(seconds_per_shot=0), dict(success_rate=0), dict(success_rate=1.5)]:
        args = dict(shots=1, seconds_per_shot=5, rate_per_second=0.1); args.update(kw)
        with pytest.raises(ValueError): estimate(**args)
