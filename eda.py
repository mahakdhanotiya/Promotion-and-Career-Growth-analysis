import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('../data/employee_data.csv')

sns.countplot(x='Promoted', data=df)
plt.show()

sns.boxplot(x='Promoted', y='Salary', data=df)
plt.show()
