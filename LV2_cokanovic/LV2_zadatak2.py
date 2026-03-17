import numpy as np
import matplotlib.pyplot as plt


data = np.loadtxt(open("mtcars.csv", "rb"), usecols=(1,2,3,4,5,6), delimiter=",", skiprows=1)
print(data)

mpg = data[:, 0]
hp = data[:, 3]
wt = data[:, 5]

wt_scaled = wt * 30

plt.scatter(mpg, hp, s=wt_scaled)


plt.xlabel("mpg")
plt.ylabel("hp")
plt.title("Ovisnost potrošnje automobila (mpg) o konjskim snagama (hp)")


plt.show()