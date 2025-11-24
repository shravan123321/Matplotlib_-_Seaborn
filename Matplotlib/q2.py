#define the dataFrame and visulizing the matiplotlib
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
df=pd.DataFrame(np.random.rand(50),columns=['data'],index=pd.date_range('2025-11-22',periods=50))
# print(df)
df.plot(figsize=(10,7))
plt.show()
