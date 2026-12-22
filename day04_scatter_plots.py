# import matplotlib.pyplot as plt

# hours = [1, 2, 3, 4, 5]
# marks = [45, 50, 65, 70, 85]

# plt.scatter(hours, marks, s=100, c="red", marker="^", edgecolor="black", linewidth=2)

# plt.show()


# import matplotlib.pyplot as plt

# hours_a = [1, 2, 3, 4, 5]
# marks_a = [40, 50, 60, 75, 85]

# hours_b = [1, 2, 3, 4, 5]
# marks_b = [45, 55, 65, 70, 80]

# plt.scatter(hours_a, marks_a, color="blue", label="Student A")
# plt.scatter(hours_b, marks_b, color="red", label="Student B")

# plt.title("Study Hours vs Student Marks")
# plt.xlabel("Study Hours")
# plt.ylabel("Marks")

# plt.legend()
# plt.grid()

# plt.show()

import matplotlib.pyplot as plt

hours_a = [1, 2, 3, 4, 5]
marks_a = [40, 50, 60, 75, 85]

hours_b = [1, 2, 3, 4, 5]
marks_b = [45, 55, 65, 70, 80]

plt.scatter(hours_a, marks_a, marker="^", color="blue", s=100, label="Student_1")
plt.scatter(hours_b, marks_b, marker="+", color="red", s=100, label="Student_2")


plt.title("Study Hours vs Student Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.legend()
plt.grid()

plt.show()

# plt.scatter(x, y) creates a scatter plot using individual data points.
# s controls marker size, while c or color changes marker colour.
# marker controls the shape of the data points.
# edgecolors and linewidths customize marker borders.
# alpha controls marker transparency.
# label assigns a name to a dataset; plt.legend() displays those names.
# Scatter plots help identify relationships between two numerical variables.
