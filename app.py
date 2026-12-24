
import pandas as pd
import matplotlib.pyplot as plt
import os
# Load student data
df = pd.read_csv("students.csv")

# Calculate total and percentage
subjects = ["Math", "Science", "English", "Computer"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# Display student records
print("\n===== STUDENT DATA ANALYZER =====")
print(df.to_string(index=False))

# Average marks
print("\nAverage Marks:")
print(df[subjects].mean())

# Topper
topper = df.loc[df["Total"].idxmax()]

print("\nTopper:")
print(topper["Name"])
print("Percentage:", topper["Percentage"], "%")

# Pass / Fail
df["Result"] = df["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print("\nStudent Results:")
print(df[["Name", "Percentage", "Result"]])

# Create charts
plt.figure(figsize=(9, 5))
plt.bar(df["Name"], df["Percentage"])
plt.title("Student Performance Analysis")
plt.xlabel("Students")
plt.ylabel("Percentage")
plt.xticks(rotation=45)
plt.tight_layout()



os.makedirs("charts", exist_ok=True)

plt.savefig("charts/performance.png")
plt.show()

# Save analyzed data
df.to_csv("charts/analyzed_students.csv", index=False)

print("\nAnalysis completed successfully!")
