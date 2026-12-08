import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Fuzzy variables
temp = ctrl.Antecedent(np.arange(0, 41, 1), 'temp')
humidity = ctrl.Antecedent(np.arange(0, 101, 1), 'humidity')
fan = ctrl.Consequent(np.arange(0, 101, 1), 'fan')

# Membership functions
temp['low'] = fuzz.trimf(temp.universe, [0, 0, 20])
temp['medium'] = fuzz.trimf(temp.universe, [15, 25, 35])
temp['high'] = fuzz.trimf(temp.universe, [30, 40, 40])

humidity['low'] = fuzz.trimf(humidity.universe, [0, 0, 40])
humidity['medium'] = fuzz.trimf(humidity.universe, [30, 50, 70])
humidity['high'] = fuzz.trimf(humidity.universe, [60, 100, 100])

fan['slow'] = fuzz.trimf(fan.universe, [0, 0, 40])
fan['medium'] = fuzz.trimf(fan.universe, [30, 50, 70])
fan['fast'] = fuzz.trimf(fan.universe, [60, 100, 100])

# Fuzzy rules
r1 = ctrl.Rule(temp['low'] & humidity['low'], fan['slow'])
r2 = ctrl.Rule(temp['medium'] | humidity['medium'], fan['medium'])
r3 = ctrl.Rule(temp['high'] | humidity['high'], fan['fast'])

# Controller
system = ctrl.ControlSystem([r1, r2, r3])
simulation = ctrl.ControlSystemSimulation(system)

# User input
simulation.input['temp'] = float(input("Temperature: "))
simulation.input['humidity'] = float(input("Humidity: "))

# Prediction
# Convert the fuzzy rule results into a single fan-speed value.
simulation.compute()
speed = simulation.output['fan']

print("Fan Speed:", round(speed, 2), "%")

if speed < 35:
    print("SLOW")
elif speed < 70:
    print("MEDIUM")
else:
    print("FAST")