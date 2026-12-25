# import matplotlib.pyplot as plt

# marks = [42, 45, 48, 49, 52, 54, 55, 62, 64, 72, 74, 82, 85]

# plt.hist(marks, bins=5, edgecolor="black")

# plt.title("Distribution of Student Marks")
# plt.xlabel("Marks")
# plt.ylabel("Number of Students")

# plt.show()


import matplotlib.pyplot as plt

marks = [35, 38, 42, 45, 48, 50, 52, 55, 58, 60, 62, 65, 68, 70, 72, 75, 78, 82, 85, 90]

plt.hist(
    marks,
    bins=6,
    range=(30, 90),
    color="skyblue",
    edgecolor="black",
    linewidth=1.5,
    alpha=0.8,
    histtype="bar",
    density=False,
    cumulative=False,
)

plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.grid(axis="y", alpha=0.3)
plt.show()


# plt.hist() creates a histogram to show the distribution of numerical data.
# bins controls how many intervals are created to group the data.
# range sets the minimum and maximum values included in the histogram.
# histtype controls the histogram style (bar, barstacked, step, stepfilled).
# density=True changes the Y-axis from frequency to probability density.
# cumulative=True displays accumulated frequency or probability.
# alpha controls the transparency of histogram bars.
# A histogram is useful for understanding how numerical data is distributed.
