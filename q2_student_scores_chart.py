# Q2 - get student scores from an API, find the average, make a bar chart
# to run: go into the data folder and start "python -m http.server 8000" first

import requests
import matplotlib.pyplot as plt

response = requests.get("http://localhost:8000/students.json", timeout=10)
response.raise_for_status()
students = response.json()
print(students)

# names and scores into two lists
names = []
scores = []
for s in students:
    names.append(s["name"])
    scores.append(s["score"])

if not scores:
    print("No scores found")
    exit()

average = sum(scores) / len(scores)
print("Average score:", round(average, 2))
print("Highest:", max(scores), "Lowest:", min(scores))

# bar chart, red dashed line = average
plt.bar(names, scores)
plt.axhline(average, color="red", linestyle="--", label="Average")
plt.title("Student Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.legend()
plt.tight_layout()
plt.savefig("student_scores.png")
print("Chart saved as student_scores.png")
