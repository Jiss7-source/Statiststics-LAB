rows=int(input("enter the no of rows:"))
cols=int(input("enter the no of columns:"))
sparse={}
print("enter the values row by row")
for i in range(rows):
    row_val=list(map(int, input().split()))
    for j in range(cols):
        if row_val[j]!=0:
            sparse[i,j]=row_val[j]

print("sparse matrix is:")
print(sparse)            