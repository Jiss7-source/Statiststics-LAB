import numpy as np
n=10
phi=(1+np.sqrt(5))/2
fib=np.round((phi**np.arange(n)-(-1/phi)**np.arange(n))/(np.sqrt(5)))
print("fibonacci series:",fib)