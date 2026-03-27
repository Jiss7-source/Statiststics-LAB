import numpy as np

n=int(input("enter the order of the square matrix:"))
matrix=[]
print("enter elmts to the array row by row")
for i in range(n):
    row=list(map(float,input(f"Row {i+1}:").split()))
    if(len(row))!=n:
        raise ValueError("enter the specified number of elmts")
    matrix.append(row)
 
A=np.array(matrix)
eigenvalues, eigenvectors =np.linalg.eig(A)
print("array:",A)
print("eigenvalues:",eigenvalues)
print("eigenvectors(colm wise):",eigenvectors)

for i in range(len(eigenvalues)):
    Av=np.dot(A,eigenvectors[:,i])
    Lv=(eigenvalues[i]*eigenvectors[:,i])
    print(f"check for eigenvalue {eigenvalues[i]}:\n")
    print("A@V=",Av)
    print(">*v",Lv)