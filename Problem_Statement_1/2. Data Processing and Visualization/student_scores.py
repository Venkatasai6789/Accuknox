import matplotlib.pyplot as plt

names = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]
scores = [85, 92, 78, 95, 88]

total = 0
count = 0

for score in scores:
    total = total + score
    count = count + 1

average = total / count
print("Average:", average)

plt.bar(names, scores)
plt.title("Student Test Scores")
plt.xlabel("Student Names")
plt.ylabel("Scores")
plt.show()
