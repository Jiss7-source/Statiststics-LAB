import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(-10,10,200)
y=np.cos(x)
plt.plot(x,y)
plt.title("graph of y=f(x)")
plt.xlabel("x")
plt.ylabel("y")
plt.tight_layout
plt.grid(True)
plt.show(block=True)