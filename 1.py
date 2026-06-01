import matplotlib.pyplot as plt

# Sample age data
ages = [18, 22, 25, 30, 35, 40, 22, 24, 28, 32, 45, 50, 60, 21, 27]

plt.hist(ages, bins=5, color='skyblue', edgecolor='black')

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.show()