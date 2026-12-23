# import matplotlib.pyplot as plt

# expenses = [3000, 2000, 1000, 4000]

# plt.pie(expenses)

# plt.show()

# import matplotlib.pyplot as plt

# expenses = [3000, 2000, 1000, 4000]
# categories = ["Food", "Travel", "Shopping", "Other"]

# plt.pie(expenses, labels=categories, autopct="%1.1f%%", startangle=90)

# plt.show()


# import matplotlib.pyplot as plt

# expenses = [3000, 2000, 1000, 4000]
# categories = ["Food", "Travel", "Shopping", "Other"]

# plt.pie(expenses, labels=categories, autopct="%1.1f%%", explode=(0.1, 0, 0, 0))

# plt.show()


# import matplotlib.pyplot as plt

# expenses = [3000, 2000, 1000, 4000]
# categories = ["Food", "Travel", "Shopping", "Other"]

# plt.pie(expenses, labels=categories, shadow=True)

# plt.show()


# import matplotlib.pyplot as plt

# expenses = [3000, 2000, 1000, 4000]
# categories = ["Food", "Travel", "Shopping", "Other"]

# plt.pie(
#     expenses,
#     labels=categories,
#     autopct="%1.1f%%",
#     startangle=90,
#     explode=(0.1, 0, 0, 0),
#     shadow=True,
#     colors=["red", "blue", "green", "orange"],
# )

# plt.title("Monthly Expenses")

# plt.show()


import matplotlib.pyplot as plt

expenses = [2500, 1500, 3000, 2000]
categories = ["Food", "Travel", "Shopping", "Rent"]

plt.pie(
    expenses,
    labels=categories,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0, 0, 0, 0.1),
    shadow=True,
    colors=["Blue", "Red", "Violet", "Yellow"],
)

plt.title("Monthly Expenses Distribution")

plt.show()
