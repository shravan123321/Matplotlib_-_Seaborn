#define the seaborn and visulization the categrical data 
# bar chat
import matplotlib.pyplot as plt
import seaborn as sns
df=sns.load_dataset('titanic')
data=df.sex.value_counts()
print(data)
x=['male','female']
y=[577,314]
plt.grid()
plt.bar(x,y)
plt.show()