import numpy as np

def get_matrix(name):
    rows=int(input(f"enter no of rows for {name}:"))
    cols=int(input(f"enter no of cols for {name}:"))
    print(f"enter elements row by row.enter {cols} values")
    matrix=[]
    for i in range(rows):
        row=list(map(float,input(f"Row {i+1}:").split()))
        if len(row)!=cols:
            raise ValueError("insufficient values")
        matrix.append(row)

    return np.array(matrix)
A=get_matrix("Array A")
B=get_matrix("Array B")
print("Array A",A)
print("Array B",B)
expr=input("enter einstein exprssn eg;ij,jk->ik: ")
res=np.einsum(expr,A,B)
print("result is",res)