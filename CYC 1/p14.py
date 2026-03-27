import numpy as np
a=np.arange(27).reshape(3,3,3)
print("original 3D array:\n",a)
diagonals=a.diagonal(axis1=-2,axis2=-1)
print("diagnls of each 2D slice:\n",diagonals)