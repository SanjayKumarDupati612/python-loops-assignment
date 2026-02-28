import numpy as np
import time

# TASK - 1 ARRAY CREATION AND BASIC MATH

temps_celsius = np.array([22, 25, 28, 24, 26])

fahrenheit = temps_celsius * 1.8 + 32

print("Celcius: ", temps_celsius)
print("Fahrenheit: ", fahrenheit)

avg = np.mean(fahrenheit)
print("Average Fahrenheit: ", round(avg, 1))
print()

# TASK - 2 ARRAY SHAPE AND STATISTICS

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print("Shape: ", scores.shape)
print("Total elements: ", scores.size)
print("Highest score: ", np.max(scores))
print("Lowest score: ", np.min(scores))
print("Range: ", np.max(scores) - np.min(scores)) 
print()

# TASK - 3 PERFORMANCE COMPARISON

arr = np.arange(1, 50001)
pylist = list(range(1, 50001))

t1 = time.perf_counter()
arr_sum = np.sum(arr)
t2 = time.perf_counter()

t3 = time.perf_counter()
pylist_sum = sum(pylist)
t4 = time.perf_counter()

numpy_time = t2 - t1
python_time = t4 - t3

print("Numpy sum: ", arr_sum)
print(f"Python sum: {pylist_sum}")
print(f"Numpy time: {numpy_time}")
print("Python time: ", python_time)
if numpy_time > 0:
    print(f"Numpy is {python_time / numpy_time:.2f}X times faster than Python")
else:
    print("Numpy time too small to measure reliably; increase input size or repeat runs.")


