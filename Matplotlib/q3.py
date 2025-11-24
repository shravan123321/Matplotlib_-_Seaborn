# define the matplotlib and visulization the line plot lib
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[5,6,8,3,1]
# plt.plot(x,y)
# plt.xlabel("X points")
# plt.ylabel("y Points")
# plt.title("this is line chart ")
# plt.show()


# colors change  line and then so visulized the line
# plt.plot(x,y,color='r')
# plt.show()


# used the the marker inline 
# plt.plot(x,y,color='b',marker='o')
# plt.show()

# used the line style
plt.plot(x,y,color='y',marker='x',linestyle='--')
plt.show()