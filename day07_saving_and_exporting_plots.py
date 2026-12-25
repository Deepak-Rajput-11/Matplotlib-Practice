# import matplotlib.pyplot as plt

# months = ["Jan", "Feb", "Mar", "Apr"]
# sales = [100, 150, 120, 180]

# plt.plot(months, sales)

# plt.title("Monthly Sales")
# plt.xlabel("Months")
# plt.ylabel("Sales")

# plt.savefig("monthly_sales.png")
# plt.savefig("sales_low.png", dpi=50)
# plt.savefig("sales_medium.png", dpi=100)
# plt.savefig("sales_high.png", dpi=300)
# plt.savefig("sales_normal.png")
# plt.savefig("sales_tight.png", bbox_inches="tight")
# plt.show()


# import matplotlib.pyplot as plt

# months = ["Jan", "Feb", "Mar", "Apr"]
# sales = [100, 150, 120, 180]

# plt.plot(months, sales)

# plt.title("Monthly Sales")
# plt.xlabel("Months")
# plt.ylabel("Sales")

# plt.savefig("sales_normal.png", facecolor="lightblue")
# plt.savefig("sales_transparent.png", transparent=True)

# plt.show()


import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 150, 180, 140, 200]

plt.plot(months, sales)

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.savefig("monthly_sales.png", dpi=300, bbox_inches="tight")

plt.show()

# plt.savefig() saves the current figure as an image file.
# dpi controls the resolution and quality of the saved image.
# bbox_inches="tight" removes unnecessary surrounding space.
# transparent=True saves the figure with a transparent background.
# facecolor changes the background colour of the saved figure.
# Save the figure before calling plt.show().
