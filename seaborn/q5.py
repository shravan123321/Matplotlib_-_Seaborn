# define the seaborn and seaborn data 
import matplotlib.pyplot as plt 
import seaborn as sns
d1=sns.load_dataset('tips')
sns.relplot(x='total_bill',y='tips',data=d1)
plt.show()