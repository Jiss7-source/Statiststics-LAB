import matplotlib.pyplot as plt
height_input=input("enter the heights in cm separated by spaces:")
height=list(map(float,height_input.split()))
plt.hist(height,bins=5,edgecolor='black')
plt.title("Distribution of classmates heights")
plt.xlabel("heights")
plt.ylabel("no of students")
plt.grid(axis='y',alpha=0.75)
plt.show()
