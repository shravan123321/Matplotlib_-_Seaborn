#define the sin cos value digram visulizations
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=np.linspace(0,10,100)
plt.plot(df,np.sin(df))
plt.plot(df,np.cos(df))
plt.title("sin0 and cos0 value visulizations: ")
plt.show()