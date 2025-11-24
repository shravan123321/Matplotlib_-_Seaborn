# stack histogram >> two continue variable at same time visulization 
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns
d1=np.random.normal(50)
d2=np.random.normal(50)
plt.hist([d1,d2],bins=20,color=['r','y'],label=['d1','d2'])
plt.show()