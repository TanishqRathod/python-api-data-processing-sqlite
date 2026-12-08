import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "https://dummyjson.com/users?limit=10&select=firstName,age"
data = requests.get(url).json()["users"]

df = pd.DataFrame(data)
average = df["age"].mean()
print(f"Average score: {average:.2f}")

plt.bar(df["firstName"], df["age"])
plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.1f}")
plt.title("Student Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.legend()
plt.show()