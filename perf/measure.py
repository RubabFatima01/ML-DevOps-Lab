import json, time, statistics, os

def sample_work():
    s = 0
    for i in range(100000):
        s += i * i
    return s

def measure(n=20):
    times = []
    for _ in range(n):
        start = time.perf_counter()
        sample_work()
        times.append(time.perf_counter() - start)
    result = {
        "mean": statistics.mean(times),
        "p95": sorted(times)[int(0.95 * len(times)) - 1],
        "n": n,
        "times": times
    }
    os.makedirs("perf", exist_ok=True)
    with open("perf/result.json", "w") as f:
        json.dump(result, f, indent=2)
    print(f"Mean: {result['mean']:.6f}s, p95: {result['p95']:.6f}s")
    return result

if __name__ == "__main__":
    measure()