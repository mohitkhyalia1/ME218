import pandas as pd
import matplotlib.pyplot as plt

file_path = 'G23.xlsx'
df = pd.read_excel(file_path)

x = df.iloc[:, 2]  
y = df.iloc[:, 1]  

plt.figure(figsize=(10, 6))
plt.plot(x, y, marker='o', linestyle='-', color='b', label='Data Trend', markeredgewidth=0.5)

plt.xlabel('Big Deform Value')
plt.ylabel('Load Value')
plt.title('Graph of Load Value vs Big Deform Value')
plt.grid(True)
plt.legend()

plt.show()