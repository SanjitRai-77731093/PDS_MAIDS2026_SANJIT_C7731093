#Task 1
import numpy as np
import sensor

a = np.array([2, 3, 4])
print(a)
print(a.dtype)
b = np.array([1.2, 3.5, 5.1])
print(b.dtype)
#Why can’t NumPy mix integers and floats freely?
#NumPy uses one data type for all elements in an array. So, when integers and floats are mixed,
#it converts integers into floats to keep the data consistent.

#Task 2
c = np.array([[1, 2], [3, 4]], dtype=complex)
print(c)

#ndarray
#ndarray stands for N-dimensional array.It is the main data structure in NumPy
# used to store multiple values of the same data type in rows and columns.

#shape - Shape in NumPy tells us the number of rows and columns in an array.
#We use .shape to check the dimensions of an array.

#dtype- dtype in NumPy tells us the data type of the elements stored in an array.
#We use .dtype to check the data type.

#Task 3
zeros = np.zeros((3, 4))
print(zeros)
ones = np.ones((2, 3), dtype=np.int16)
print(ones)
empty = np.empty((2, 3))
print(empty)

#Why is empty() dangerous?
#np.empty() is dangerous because it creates an array with uninitialized values. It may contain random or leftover memory
# values instead of zeros.
#In simple words: Never assume np.empty() contains zeros or meaningful values.

#Task 4
arrange = np.arange(10, 30, 5)
print(arrange)
linespace = np.linspace(0, 2, 9)
print(linespace)

#floating-point precision-Floating-point precision means how accurately a computer can store decimal numbers.

#Computers cannot always store decimal numbers exactly, so small rounding errors can occur.
#eg
print(0.1 + 0.2)

#why linspace is safer- np.linspace() is safer because it generates a specific number of evenly spaced values between a starting point and an ending point.

#It avoids unexpected results from floating-point steps when using np.arange().
#eg
arr = np.linspace(0, 1, 5)
print(arr)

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

#Why does * NOT mean matrix multiplication?
#In NumPy, * means element-wise multiplication, not matrix multiplication.
#It multiplies each corresponding element of two arrays.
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


Sensor case studyPY


# ---------- Mini case study: sensor data ----------
# Assumption: each ROW is one sensor, each COLUMN is one reading.
sensor = np.array([S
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
