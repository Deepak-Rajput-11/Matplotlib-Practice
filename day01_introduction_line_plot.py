# import matplotlib.pyplot as plt

# tests = [1, 2, 3, 4, 5]
# marks = [60, 75, 70, 85, 90]

# plt.plot(
#     tests,
#     marks,
#     color="blue",
#     linewidth=3,
#     linestyle=":",
#     marker="s",
# )

# plt.title("Student Performance")
# plt.xlabel("Test Number")
# plt.ylabel("Marks")

# plt.show()


import matplotlib.pyplot as plt

tests = [1, 2, 3, 4, 5]

student1 = [65, 70, 75, 80, 85]
student2 = [60, 68, 72, 78, 90]

plt.plot(tests, student1, label="Student 1", color="blue", marker="o")
plt.plot(tests, student2, label="Student 2", color="red", marker="s")

plt.title("Student Performance")
plt.xlabel("Test Number")
plt.ylabel("Marks")

plt.legend()
plt.grid()
plt.show()

# plt.plot(x, y) creates a line graph using X and Y values.
# color, linewidth, linestyle and marker customize the line.
# label gives a name to a line; plt.legend() displays those names.
# plt.title(), plt.xlabel() and plt.ylabel() add graph descriptions.
# plt.grid() adds reference lines to help read data values.
# plt.show() displays the completed graph.
