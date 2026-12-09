
import requests
import time
import csv

url = "http://127.0.0.1:5000/test"

results = []

print("Starting controlled HTTP experiment...")
print("--------------------------------------")

for i in range(1, 8):
    start = time.perf_counter()

    response = requests.get(url, timeout=5)

    end = time.perf_counter()

    response_time = (end - start) * 1000

    results.append([
        i,
        response.status_code,
        round(response_time, 3),
        "Accepted" if response.status_code == 200 else "Rejected"
    ])

    print(
        f"Request {i}: "
        f"Status={response.status_code}, "
        f"Time={response_time:.3f} ms"
    )

    time.sleep(0.2)

with open("no_rate_limit_results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Request",
        "Status_Code",
        "Response_Time_ms",
        "Result"
    ])

    writer.writerows(results)

print("--------------------------------------")
print("Results saved to no_rate_limit_results.csv")
