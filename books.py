import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')
print(data.head())

sns.boxplot(data=data, x='Embarked', y='Age')
plt.title('Age Distribution by Embarkation Point')
plt.show()

plt.scatter(x=data['Fare'], y=data['Survived'])
plt.xlabel('Fare')
plt.ylabel('Survived')
plt.title('Fare vs Survival')
plt.show()

plt.scatter(x=data['Parch'], y=data['Survived'])
plt.xlabel('Parch')
plt.ylabel('Survived')
plt.title('Parch vs Survival')
plt.show()

plt.scatter(x=data['SibSp'], y=data['Survived'])
plt.xlabel('SibSp')
plt.ylabel('Survived')
plt.title('SibSp vs Survival')
plt.show()

association_categorical = pd.crosstab(data['Gender'], data['Embarked'])
print("\nAssociation between Gender and Embarked:")
print(association_categorical)