import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    "Name": ["Ali","Sara","John","Mike","Anu"],
    "Math": [78, 90, 85, 60, 88],
    "Science": [82, 95, 80, 65, 92],
    "English": [75, 88, 78, 70, 85]
}

df = pd.DataFrame(data)

# Calculating  Total Marks
df["Total"] = df[["Math","Science","English"]].sum(axis=1)


# 1. Bar Chart (Total Marks)
plt.bar(df["Name"], df["Total"])
plt.title("Student Total Marks")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.show()


# 2. Line Chart (Math Marks)
plt.plot(df["Name"], df["Math"])
plt.title("Math Marks Trend")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


# 3. Histogram (Total Marks)
plt.hist(df["Total"])
plt.title("Distribution of Total Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (Math vs Science)
plt.scatter(df["Math"], df["Science"])
plt.title("Math vs Science Marks")
plt.xlabel("Math Marks")
plt.ylabel("Science Marks")
plt.show()