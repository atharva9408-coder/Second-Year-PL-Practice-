import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]
plt.figure(figsize=(12, 8))

#Line Plot
plt.subplot(2, 3, 1)
plt.plot(x, y, marker='o')
plt.title("Line Plot")
plt.xlabel("X")
plt.ylabel("Y")

#Scatter Plot
plt.subplot(2, 3, 2)
plt.scatter(x, y, color='red')
plt.title("Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")

#Box Plot
plt.subplot(2, 3, 3)
plt.boxplot(y)
plt.title("Box Plot")

#Bar Chart
plt.subplot(2, 3, 4)
plt.bar(x, y, color='green')
plt.title("Bar Chart")
plt.xlabel("X")
plt.ylabel("Y")

#Pie Chart
plt.subplot(2, 3, 5)
labels = ['A', 'B', 'C', 'D', 'E']
plt.pie(y, labels=labels, autopct='%1.1f%%')
plt.title("Pie Chart")

#Display
plt.tight_layout()
plt.show()
