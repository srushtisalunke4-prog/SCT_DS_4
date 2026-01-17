# Task 04: Accident Data Analysis
import pandas as pd
import matplotlib.pyplot as plt

data = {"Time":["Morning","Evening","Night"],"Accidents":[120,200,80]}
df = pd.DataFrame(data)
df.plot(kind="bar", x="Time", y="Accidents", title="Accidents by Time of Day")
plt.show()
