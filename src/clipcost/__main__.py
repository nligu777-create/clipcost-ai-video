import argparse, json, sys
from .core import estimate, shots_for_budget, compare, EXAMPLE_RATES

def main(argv=None):
    p = argparse.ArgumentParser(prog="clipcost", description="Estimate AI video generation cost (editable estimates, not official prices).")
    p.add_argument("--shots", type=int, default=15)
    p.add_argument("--seconds", type=float, default=6, help="seconds per shot")
    p.add_argument("--rate", type=float, default=None, help="your USD/sec; default: --tier example rate")
    p.add_argument("--tier", choices=sorted(EXAMPLE_RATES), default="standard")
    p.add_argument("--resolution", default="720p", choices=["480p","720p","1080p","4k"])
    p.add_argument("--retakes", type=float, default=2, help="planned extra takes per shot")
    p.add_argument("--success-rate", type=float, default=0.7)
    p.add_argument("--budget", type=float, default=None, help="also show how many shots fit")
    p.add_argument("--compare", action="store_true", help="compare example tiers")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    rate = a.rate if a.rate is not None else EXAMPLE_RATES[a.tier]
    kw = dict(resolution=a.resolution, retakes_per_shot=a.retakes, success_rate=a.success_rate)
    try:
        e = estimate(a.shots, a.seconds, rate, **kw)
        out = e.to_dict()
        if a.budget is not None:
            out["budget"] = a.budget
            out["shots_that_fit"] = shots_for_budget(a.budget, a.seconds, rate, **kw)
        if a.compare:
            out["tier_comparison_example_rates"] = compare(a.shots, a.seconds, **kw)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    if a.json:
        print(json.dumps(out, indent=2)); return 0
    print("ClipCost estimate (editable estimate, NOT an official price)")
    print(f"  {e.shots} shots x {e.seconds_per_shot:g}s @ ${rate:g}/s, {e.resolution} (x{e.resolution_factor})")
    print(f"  one clean pass:      ${e.one_pass_cost:.2f}")
    print(f"  expected attempts:   {e.expected_attempts_per_shot:.2f} per shot "
          f"(retakes {a.retakes:g}, success rate {a.success_rate:g})")
    print(f"  expected total:      ${e.expected_total_cost:.2f}")
    print(f"  final video:         {e.final_seconds:g}s  (${e.cost_per_final_second:.2f} per final second)")
    print(f"  seconds generated:   {e.expected_seconds_generated:g}s incl. failures")
    if a.budget is not None:
        print(f"  budget ${a.budget:.2f} fits {out['shots_that_fit']} shots at these settings")
    if a.compare:
        print("  tier comparison (example rates, edit to your plan):")
        for r in out["tier_comparison_example_rates"]:
            print(f"    {r['tier']:<9} ${r['rate_per_second']:g}/s -> ${r['expected_total_cost']:.2f}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
