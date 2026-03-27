import numpy as np
arr=np.array(list(map(float, input("enter elmts of array separated by spaces:").split())))
avg=np.mean(arr)
variance=np.var(arr)
deviation=np.std(arr)
print("mean is",avg)
print("variance is",variance)
print("std dev is",deviation)