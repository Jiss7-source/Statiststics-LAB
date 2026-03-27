import numpy as np
import matplotlib.pyplot as plt
y=np.array(list(map(float, input("enter elmts separated by spaces:").split())))
x=np.arange(len(y))
plt.plot(x,y,marker='o',color='b',linestyle='-',label='User Data')
plt.xlabel("Index")
plt.ylabel("Values")
plt.title("line graph on user input")
plt.legend()
plt.show()