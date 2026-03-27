import numpy as np

arr=np.array(list(map(int,input("enter array elmts space separated:").split())))
n=int(input("enter the order (n):"))
difff=np.diff(arr,n=n)
print("original array",arr)
print(f"{n}th order difference is:",difff)