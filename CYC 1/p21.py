import numpy as np
rows=int(input("enter no of rows:"))
cols=int(input("enter no of cols:"))
A=[]
print(f"enter elmts row by row.enter {cols} space separated nos:")
for i in range(rows):
    elmts=list(map(float, input(f"Row {i+1}:").split()))
    if len(elmts)!=cols:
        raise ValueError("values insufficient")
    A.append(elmts)
A=np.array(A)
Q, R =np.linalg.qr(A)
print("matrix Q\n")
print(Q)
print("matrix R\n")
print(R)
print("check if Q@R equals A:",np.allclose(A,Q@R))