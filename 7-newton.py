import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return x**2 - 2*x - 5

def df(x):
    return 2*x - 2

def d2f(x):
    return 2

x = 10

for i in range(10):
    print(i+1 , x , f(x))

    x_new = x - df(x)/d2f(x)

    if abs(x_new - x) < 1e-6:
        x = x_new
        break

    x = x_new

print("Optimal x:", x)
print("Minimum Value: ", f(x))

X = np.linspace(-2 , 12 , 400)
plt.plot(X , f(X))
plt.scatter(x , f(x) , color="red" ,marker="*" , s=100 , label="Minimum Point")
plt.xlabel("x")
plt.ylabel("f(x)") 
plt.title("Newton's Method for Optimization")
plt.grid()
plt.show()