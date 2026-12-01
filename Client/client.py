import sys
import time
import urllib.request, urllib.error

if len(sys.argv) < 2:
    print("Usage: python client.py <url>")
    sys.exit(1)

url = sys.argv[1]

result = []

for i in range(1, 6):
    start_time = time.perf_counter()
    status = ""

    try:
        with urllib.request.urlopen(url) as response:
            response.read()
            status = response.status
    except urllib.error.URLError:
        status = "ERROR"

    end_time = time.perf_counter()

    latency = end_time - start_time

    result.append([i, latency, status])

print("Iteration | Latency (s) | Status")
print("----------+-------------+-------")
for i, latency, status in result:
    print(f"{i:<9} | {latency:<11.4f} | {status}")

first = result[0][1]
rest = [latency for _, latency, _ in result[1:]]
avg_rest = sum(rest) / len(rest)

print()
print(f"First request (cache miss):   {first:.4f} s")
print(f"Average of requests 2-5 (hits): {avg_rest:.4f} s")
if avg_rest > 0:
    print(f"Speedup: {first / avg_rest:.1f}x faster")

