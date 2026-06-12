import pandas as pd
import random

rows = []

for _ in range(500):
    cgpa = round(random.uniform(5.5, 10.0), 2)
    internships = random.randint(0, 5)
    projects = random.randint(0, 8)
    coding_skills = random.randint(40, 100)
    communication_skills = random.randint(40, 100)
    aptitude_score = random.randint(40, 100)
    certifications = random.randint(0, 10)

    score = (
        cgpa * 8 +
        internships * 4 +
        projects * 3 +
        coding_skills * 0.3 +
        communication_skills * 0.2 +
        aptitude_score * 0.2 +
        certifications * 2
    )

    placed = 1 if score > random.randint(100, 140) else 0

    rows.append([
        cgpa, internships, projects,
        coding_skills, communication_skills,
        aptitude_score, certifications, placed
    ])

columns = [
    "cgpa","internships","projects",
    "coding_skills","communication_skills",
    "aptitude_score","certifications","placed"
]

pd.DataFrame(rows, columns=columns).to_csv("placement.csv", index=False)
print("placement.csv generated")
