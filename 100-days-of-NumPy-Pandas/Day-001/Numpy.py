import numpy as np
import pandas as pd

np.random.seed(42)

# print(np.__version__)
# print(pd.__version__)

# arr = np.array([10,20,30,40])
# print(arr)
# print(type(arr))
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)

# arr1 = np.zeros(3)
# print(arr1)
# arr2 = np.ones(5)
# print(arr2)
# arr3 = np.arange(1,11)
# print(arr3)
# arr4 = np.linspace(0, 100, 5)
# print(arr4)
# arr5 = np.eye(5)
# print(arr5)
# arr6 = np.random.rand(3,3)
# print(arr6)


# # Numpy performs vectorization operations directly on 
# # arrays without the need for writing an explicit loop.

# a = np.array([10, 20, 30, 40, 50])
# b = np.array([1,2,3,4,5])

# print(a+b)
# print(a-b)
# print(a/b)
# print(a*b)
# print(a**b)

# data = np.array([10,20,30,40,50])
# print(np.mean(data))
# print(np.median(data))
# print(np.std(data))
# print(np.var(data))
# print(np.min(data))
# print(np.max(data))
# print(np.sum(data))






# Assignment

arr = np.arange(1,21)
print(arr)

arr1 = np.array([1,2,3,4,5,6,7,8,9])
arr2 = arr1.reshape(3,3)
print(arr2)

print(arr1.ndim)
print(arr1.shape)
print(arr1.size)
print(arr1.dtype)
print(arr[:3])


print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))
print(arr[arr > 10])
print((arr-min(arr))/(max(arr)-min(arr)))

arr5 = np.arange(1,25)
print(arr5)
arr6 = arr5.reshape(4,6)
print(arr6)




