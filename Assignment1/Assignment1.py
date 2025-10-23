import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

data = pd.read_csv("~\Documents\IU\InProgressCourses\AppliedDS\Assignment1\ign.csv")


averages = data.groupby('platform')['score'].mean()
sorted_averages = averages.sort_values(ascending=False)
plt.bar(data['platform'].unique()[:10], sorted_averages[:10])
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()