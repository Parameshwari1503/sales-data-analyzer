import numpy as np
import matplotlib.pyplot as plt
sales = np.array([1000, 1500, 1200,1800])
months = ["jan", "feb","mar", "apr"]
total = np.sum(sales)
average = np.mean(sales)
print("total:", total)
print("average:", average)
plt.plot(months, sales)
plt.title("monthly sales")
plt.show()
plt.bar(months, sales)
plt.title("monthly sales - bar chart")
plt.show()
max_index = sales.index(max(sales))
print("highest month:", months[max_index])
min_index = sales.index(min(sales))
print("lowest month:", months[min_index])
print("total sales:", total)
print("average sales:", average)



