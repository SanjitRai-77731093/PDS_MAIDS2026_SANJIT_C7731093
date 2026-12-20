#Task 1
import numpy as np
a = np.array([2, 3, 4])
print(a)
print(a.dtype)
b = np.array([1.2, 3.5, 5.1])
print(b.dtype)

#Task 2
c = np.array([[1, 2], [3, 4]], dtype=complex)
print(c)

#Task 3
zeros = np.zeros((3, 4))
print(zeros)
ones = np.ones((2, 3), dtype=np.int16)
print(ones)
empty = np.empty((2, 3))
print(empty)

#Task 4
arrange = np.arange(10, 30, 5)
print(arrange)
linespace = np.linspace(0, 2, 9)
print(linespace)
#mini exercise
from numpy import pi
x = np.linspace(0, 2 * pi, 100)
y = np.sin(x)
print(y)

a = np.array([20, 30, 40, 50])
print(a)
b = np.arange(4)
print(b)

#Task 5
sub = a - b
mul = b ** 2
res = 10 * np.sin(a)
print(sub)
print(mul)
print(res)

m = np.array([[1, 2],
              [3, 4]])

n = np.array([[5, 6],
              [7, 8]])

print(m * n)

#Task 6
A = np.array([[1, 1], [0, 1]])
B = np.array([[2, 0], [3, 4]])
A * B     # elementwise
A @ B     # matrix product

b = np.arange(12).reshape(3, 4)
print(b)
  
#Task 7: Axis operations

b.sum(axis=0) # column sums
b.min(axis=1) # row minimums
b.cumsum(axis=1)

#Indexing, Slicing & Masking
a = np.arange(10) ** 3
print(a)

#Task 8: Slicing
print(a[2])
print(a[2:5])
print(a[:6:2])
print(a[::-1])

#Boolean masking
print(a[a > 100])

#Task 9 : 2D indexing
def f(x, y):
    return 10 * x + y
b = np.fromfunction(f, (5, 4), dtype=int)
print(b[:, 1])
print(b[1:3, :])

#Shape Manipulation & Restructuring
a = np.floor(10 * np.random.random((3, 4)))
print(a)

#Task 10 : Shape operations
print(a.shape)
print(a.ravel())
print(a.reshape(6, 2))
print(a.T)

#Task 11: Stacking & splitting
print(np.vstack((a, a)))
print(np.hstack((a, a)))
print(np.hsplit(a, 2))


#Sensor case studyPY


# ---------- Mini case study: sensor data ----------
# Assumption: each ROW is one sensor, each COLUMN is one reading.
sensor = np.array([
    [21.5, 22.1, 21.9],
    [20.9, 21.3, 21.0],
    [22.4, 22.8, 23.0],
])

# 1. Mean temperature per sensor (average across the columns of each row)
sensor_means = sensor.mean(axis=1)
print("1. Mean per sensor:", sensor_means)

# 2. Maximum temperature overall (no axis -> whole array)
print("2. Max overall:", sensor.max())

# 3. Normalise readings (min-max scaling to the range 0-1)
normalised = (sensor - sensor.min()) / (sensor.max() - sensor.min())
print("3. Normalised:\n", normalised.round(3))
# Alternative: z-score normalisation = (sensor - sensor.mean()) / sensor.std()

# 4. Readings greater than the overall mean
overall_mean = sensor.mean()
mask = sensor > overall_mean  # boolean array, True where reading > mean
print("4. Overall mean:", round(overall_mean, 3))
print("   Mask:\n", mask)
print("   Readings above mean:", sensor[mask])

# ---------- Challenge ----------
data = np.random.randint(0, 100, size=(10, 5))
col_means = data.mean(axis=0)     # one mean per column
centred = data - col_means        # broadcasting subtracts each column's mean
print(centred.mean(axis=0).round(10))   # ~0 for every column
high = centred[centred > data.std(axis=0)]
print(high)