from scipy import stats
import matplotlib.pyplot as plt
import random

points = 20
x = [random.randint(2, 16) for _ in range(points)]
y = [random.randint(50, 111) for _ in range(points)]

x = [89,43,36,36,95,10,66,34,38,20,26,29,48,64,6,5,36,66,72,40]
y = [21,46,3,35,67,95,53,72,58,10,26,34,90,33,38,20,56,2,47,15]


slope, intercept, r, p, err = stats.linregress(x, y)
get_point_on_slope = lambda x_val: slope * x_val + intercept

model = list(map(get_point_on_slope, x))

print(f"Relation={r}")
#print(get_point_on_slope(10))

plt.scatter(x,y)
#plt.plot(10, get_point_on_slope(10))
plt.plot(x, model)

plt.show()