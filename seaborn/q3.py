# define the seaborn and visulization the pychart
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns
long=['c','c++','DSA','Python']
students=[20,50,70,60]
plt.pie(students,labels=long)
plt.title("Pychart ")
plt.show()