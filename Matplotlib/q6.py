#define the data column visulizations
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
# create the data and store  the variable data
data=np.linspace(0,10,100)
# featching the data column and row
plt.subplot(1,2,1)
plt.plot(data,np.sin(data))
plt.subplot(1,2,2)
plt.plot(data,np.cos(data))
plt.title("Data visulation the row and column ")

plt.show()