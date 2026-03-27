import numpy as np
x=np.array(list(map(float,input("enter array elmts space separated for arr 1:").split())))
y=np.array(list(map(float,input("enter array elmts space separated for arr 2:").split())))
if len(x)!=len(y):
    raise ValueError("both arrays must contain equal no of elmts")
cormatrix=np.corrcoef(x,y)
print("1st array:",x)
print("2nd array:",y)
print("corr matrix:",cormatrix)
print("pearson corrn:",cormatrix[0,1])