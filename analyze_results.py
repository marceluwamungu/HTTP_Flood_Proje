
import pandas as pd
import matplotlib.pyplot as plt

# Load experimental data
protected = pd.read_csv("rate_limit_enabled_results.csv")
unprotected = pd.read_csv("no_rate_limit_results.csv")

# Calculate measurements
def calculate_metrics(data, configuration):
    accepted = data[data["Status_Code"] == 200]
    rejected = data[data["Status_Code"] == 429]

    return {
        "Configuration": configuration,
        "Total_Requests": len(data),
        "Accepted_Requests": len(accepted),
        "Rejected_Requests": len(rejected),
        "Rejection_Percentage": round(
            len(rejected) / len(data) * 100, 2
        ),
        "Average_Response_Time_ms": round(
            data["Response_Time_ms"].mean(), 3
        ),
        "Average_Accepted_Time_ms": round(
            accepted["Response_Time_ms"].mean(), 3
        ) if len(accepted) else 0
    }


# Create comparison
summary = pd.DataFrame([
    calculate_metrics(unprotected, "Without Rate Limiting"),
    calculate_metrics(protected, "With Rate Limiting")
])

print("\nEXPERIMENTAL COMPARISON")
print(summary.to_string(index=False))

# Save summary
summary.to_csv("experiment_summary.csv", index=False)

# Graph 1: Accepted and rejected requests
summary.plot(
    x="Configuration",
    y=["Accepted_Requests", "Rejected_Requests"],
    kind="bar",
    figsize=(9, 5)
)

plt.title("HTTP Requests: Protected vs Unprotected")
plt.ylabel("Number of Requests")
plt.xlabel("Server Configuration")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("request_comparison.png", dpi=300)
plt.show()

# Graph 2: Average response time
summary.plot(
    x="Configuration",
    y="Average_Accepted_Time_ms",
    #y="Average_Response_Time_ms",
    kind="bar",
    figsize=(9, 5),
    legend=False
)

plt.title("Average Response Time of Accepted Requests")
plt.ylabel("Response Time (ms)")
plt.xlabel("Server Configuration")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("response_time_comparison.png", dpi=300)
plt.show()

print("\nAnalysis completed successfully!")
print("Created: experiment_summary.csv")
print("Created: request_comparison.png")
print("Created: response_time_comparison.png")
