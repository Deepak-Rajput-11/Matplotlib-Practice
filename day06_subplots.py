# import matplotlib.pyplot as plt

# months = ["Jan", "Feb", "Mar", "Apr"]
# sales = [100, 150, 120, 180]
# expenses = [80, 100, 90, 130]

# fig, axes = plt.subplots(1, 2)

# axes[0].plot(months, sales)
# axes[0].set_title("Monthly Sales")
# axes[0].set_xlabel("Months")
# axes[0].set_ylabel("Sales")

# axes[1].bar(months, expenses)
# axes[1].set_title("Monthly Expenses")
# axes[1].set_xlabel("Months")
# axes[1].set_ylabel("Expenses")

# plt.show()


# import matplotlib.pyplot as plt

# months = ["Jan", "Feb", "Mar", "Apr"]
# sales = [100, 150, 120, 180]
# expenses = [80, 100, 90, 130]

# fig, axes = plt.subplots(2, 1, figsize=(12, 5), sharey=True)

# axes[0].plot(months, sales)
# axes[0].set_title("Monthly Sales")
# axes[0].set_xlabel("Months")
# axes[0].set_ylabel("Sales")

# axes[1].bar(months, expenses)
# axes[1].set_title("Monthly Expenses")
# axes[1].set_xlabel("Months")
# axes[1].set_ylabel("Expenses")

# plt.tight_layout()
# plt.show()


import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 150, 180, 140, 200]
expenses = [80, 100, 110, 90, 130]

fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

axes[0].plot(months, sales)
axes[0].set_title("Monthly Sales")
axes[0].set_xlabel("Months")
axes[0].set_ylabel("Sales")

axes[1].bar(months, expenses)
axes[1].set_title("Monthly Expenses")
axes[1].set_xlabel("Months")
axes[1].set_ylabel("Expenses")

plt.tight_layout()
plt.show()

# plt.subplots(rows, columns) creates multiple plotting areas in one figure.
# fig represents the complete figure, while axes represents individual subplots.
# axes[index] accesses a specific subplot.
# axes[index].plot() and axes[index].bar() create charts in individual subplots.
# set_title(), set_xlabel(), and set_ylabel() customize each subplot.
# figsize controls the overall figure size (width, height).
# sharex=True and sharey=True share axis scales between subplots.
# plt.tight_layout() automatically adjusts spacing between subplots.
