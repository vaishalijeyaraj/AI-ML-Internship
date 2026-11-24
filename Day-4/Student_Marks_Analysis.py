
import numpy as np


students = np.array([
    "Rahul", "Priya", "Arun",
    "Sneha", "Karthik", "Divya"
])

subjects = np.array([
    "Python", "Java", "Maths"
])

marks = np.array([
    [85, 90, 88],
    [92, 95, 89],
    [65, 70, 75],
    [45, 55, 50],
    [78, 82, 80],
    [88, 91, 94]
])


print("STUDENT MARKS")
print("-" * 45)

for i in range(len(students)):
    print(students[i], ":", marks[i])


total = np.sum(marks, axis=1)

average = np.round(
    np.mean(marks, axis=1), 2
)

print("\nSTUDENT PERFORMANCE")
print("-" * 45)

for i in range(len(students)):
    print(
        students[i],
        "Total:", total[i],
        "Average:", average[i]
    )


subject_average = np.round(
    np.mean(marks, axis=0), 2
)

highest = np.max(marks, axis=0)
lowest = np.min(marks, axis=0)

print("\nSUBJECT ANALYSIS")
print("-" * 45)

for i in range(len(subjects)):
    print(
        subjects[i],
        "Average:", subject_average[i],
        "Highest:", highest[i],
        "Lowest:", lowest[i]
    )


topper_index = np.argmax(total)

print("\nCLASS TOPPER")
print(students[topper_index])
print("Total Marks:", total[topper_index])


passed = np.all(marks >= 50, axis=1)

print("\nPASSED STUDENTS")
print(students[passed])



needs_improvement = np.any(
    marks < 50, axis=1
)

print("\nSTUDENTS NEEDING IMPROVEMENT")
print(students[needs_improvement])



high_performers = average > 80

print("\nHIGH PERFORMERS")
print(students[high_performers])



sorted_indices = np.argsort(total)[::-1]

print("\nSTUDENT RANKING")
print("-" * 45)

for rank, i in enumerate(sorted_indices, start=1):
    print(
        rank,
        students[i],
        "Total:", total[i]
    )


groups = np.array_split(
    np.arange(len(students)), 2
)

print("\nSTUDENT GROUPS")

for i, group in enumerate(groups, start=1):
    print("Group", i, ":", students[group])



print("\nFINAL CLASS REPORT")
print("-" * 45)

print("Class Average:", round(np.mean(marks), 2))
print("Highest Mark:", np.max(marks))
print("Lowest Mark:", np.min(marks))
print("Total Students:", len(students))
print("Passed:", np.sum(passed))
print("Failed:", np.sum(~passed))

print("\nANALYSIS COMPLETED!")
