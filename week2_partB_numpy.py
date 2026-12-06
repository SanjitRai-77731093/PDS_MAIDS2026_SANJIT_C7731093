import numpy as np

scores = np.array([
    [55, 62, 71, 68],
    [78, 85, 88, 90],
    [45, 50, 48, 52],
    [90, 92, 94, 96],
    [60, 65, 70, 75]
])

# ---------- Task 1: Understand the Data ----------
print("Shape:", scores.shape)             # (5, 4)
n_students, n_assessments = scores.shape
print("Students:", n_students)            # 5 -> number of rows (shape[0])
print("Assessments:", n_assessments)      # 4 -> number of columns (shape[1])
# Answer: the array is 5 x 4, so there are 5 students and 4 assessments.

# ---------- Task 2: Average Performance ----------
student_avg = scores.mean(axis=1)         # axis=1 averages ACROSS columns, one value per row
assessment_avg = scores.mean(axis=0)      # axis=0 averages DOWN rows, one value per column
print("Average per student:", student_avg)        # [64.   85.25 48.75 93.   67.5 ]
print("Average per assessment:", assessment_avg)  # [65.6 70.8 74.2 76.2]
# Answer: Student 4 has the highest average (93); Student 3 the lowest (48.75).
# Scores rise from assessment 1 to 4 on average, so performance improves over the module.

# ---------- Task 3: Pass / Fail Analysis ----------
PASS_MARK = 40
passed_each = scores >= PASS_MARK              # boolean array, True where score >= 40
passed_all = passed_each.all(axis=1)           # True only if every assessment in the row passed
print("Passed all assessments (by student):", passed_all)
print("Student numbers (1-based):", np.where(passed_all)[0] + 1)
print("Count passed all:", passed_all.sum())   # True counts as 1, so sum() counts students
# Answer: all 5 students passed all 4 assessments (lowest score is 45), so the count is 5.

# ---------- Task 4: High Performers ----------
DISTINCTION = 70
distinction_mask = student_avg >= DISTINCTION
print("Distinction students (1-based):", np.where(distinction_mask)[0] + 1)
print("Their averages:", student_avg[distinction_mask])
# Answer: Students 2 and 4 achieve a distinction on average (85.25 and 93.0).
# Student 5 (67.5) is close but below 70; note that Student 5's last two scores are >= 70.

# ---------- Task 5: Normalisation (min-max) ----------
# Formula: (x - min) / (max - min); the minimum becomes 0 and the maximum becomes 1.
normalised = (scores - scores.min()) / (scores.max() - scores.min())
print("Normalised scores:\n", normalised.round(3))
# Answer: min = 45 (Student 3), max = 96 (Student 4), so 45 -> 0.0 and 96 -> 1.0.
# Note: this uses the global min/max. Column-wise normalisation would use axis=0 instead.

# ---------- Task 6: Data Filtering ----------
overall_mean = scores.mean()
above_mean = scores[scores > overall_mean]     # boolean indexing returns a 1-D array
print("Overall mean:", overall_mean)           # 71.7
print("Scores above mean:", above_mean)
print("Count:", above_mean.size)               # could also use (scores > overall_mean).sum()
# Answer: the overall mean is 71.7, and 9 scores lie above it:
# 78, 85, 88, 90 (Student 2), 90, 92, 94, 96 (Student 4) and 75 (Student 5).
# The values appear in row order because boolean indexing scans row by row.

# ---------- Task 7: Reflection ----------
# Why is NumPy more suitable than Python lists?
# - Vectorised operations: scores.mean(axis=1) or scores >= 40 apply to the whole
#   array at once, with no explicit loops, so code is shorter and less error-prone.
# - Axis-aware functions (mean, max, all) handle rows and columns directly.
# - NumPy arrays are stored in contiguous memory with a fixed type, so they are
#   much faster and use less memory than nested lists, which matters for large data.
# - Boolean masking and broadcasting make filtering and normalising one-liners.
# Which task would be hardest without NumPy?
# - Task 5 (normalisation) or Task 2 (column averages) would be hardest: with
#   nested lists you need nested loops, to flatten the data to find the global
#   min/max, and to rebuild a new 2-D list, whereas NumPy does it in one line.