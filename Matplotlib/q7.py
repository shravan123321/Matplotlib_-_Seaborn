# define the data row and column by visulization the follow chart
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt 
# data store the variable 
d1=np.linspace(0,10,100)
# so featching the data of
plt.subplot(1,2,1)
plt.plot(d1,np.sin(d1))
plt.subplot(1,2,2)
plt.plot(d1,np.cos(d1))
plt.subplot(2,2,3)
plt.plot(d1,np.tan(d1))
plt.subplot(2,2,4)
plt.plot(d1,np.cos(d1+1))
plt.title("2 row and 2 column")
plt.show()