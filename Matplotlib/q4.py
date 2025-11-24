# define the data visulation and used the libeary matplotly
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[5,6,8,3,1]
z=[9,7,6,4,1]
plt.plot(x,y,color='y',marker='x',linestyle='--',label='line 1',markersize=20,linewidth=7)
plt.plot(x,z,color='m',marker='o',linestyle=':',label='line 2',markersize=17,linewidth=5)
plt.xlabel("X Points")
plt.ylabel("Y points")
plt.legend()
plt.title("two line visulazing the data ")
plt.show()
