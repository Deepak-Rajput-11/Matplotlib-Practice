# import matplotlib.pyplot as plt

# students = ["Rahul", "Aman", "Priya", "Neha"]
# marks = [75, 85, 90, 65]

# plt.bar(
#     students,
#     marks,
#     color="skyblue",
#     width=0.5,
#     edgecolor="black"
# )

# plt.title("Student Marks")
# plt.xlabel("Students")
# plt.ylabel("Marks")

# plt.show()

# import matplotlib.pyplot as plt

# students = ["Rahul", "Aman", "Priya", "Neha"]
# marks = [75, 85, 90, 65]

# bars = plt.bar(students, marks, color="skyblue")

# plt.bar_label(bars)

# plt.title("Student Marks")
# plt.xlabel("Students")
# plt.ylabel("Marks")

# plt.show()

# import matplotlib.pyplot as plt

# students = ["Rahul", "Aman", "Priya", "Neha"]
# marks = [75, 85, 90, 65]

# plt.barh(students, marks, color="orange")

# plt.title("Student Marks")
# plt.xlabel("Marks")
# plt.ylabel("Students")

# plt.show()

import matplotlib.pyplot as plt

subjects = ["Python", "C++", "DBMS", "Maths", "DSA"]
marks = [85, 78, 90, 72, 88]

bars = plt.bar(subjects, marks, color="lightgreen", edgecolor="black")

plt.bar_label(bars)

plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.show()


# plt.bar(x, height) creates a vertical bar chart.
# plt.barh() creates a horizontal bar chart.
# color, width and edgecolor customize the appearance of bars.
# plt.bar() returns a Bar Container that can be stored in a variable.
# plt.bar_label(bars) displays the exact values on top of the bars.
# Bar charts are useful for comparing values across different categories.
