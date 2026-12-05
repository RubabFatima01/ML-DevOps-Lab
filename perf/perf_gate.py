import json, os, sys

def load(path):
    with open(path) as f:
        return json.load(f)

if __name__ == "__main__":
    if not os.path.exists("perf/baseline.json"):
        print("No baseline found, saving current result as baseline")
        data = load("perf/result.json")
        with open("perf/baseline.json", "w") as f:
            json.dump(data, f, indent=2)
        sys.exit(0)

    baseline = load("perf/baseline.json")
    current = load("perf/result.json")
    base_mean = baseline["mean"]
    curr_mean = current["mean"]
    worse_pct = (curr_mean - base_mean) / base_mean * 100
    print(f"Baseline mean: {base_mean:.6f}s")
    print(f"Current mean: {curr_mean:.6f}s")
    print(f"Worse by: {worse_pct:.2f}%")

    if worse_pct > 20:
        print("FAIL: mean time more than 20% worse than baseline")
        sys.exit(1)
    print("PASS: within 20% of baseline")