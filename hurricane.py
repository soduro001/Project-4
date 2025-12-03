import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from fitting_functions import *

data = np.loadtxt("Hurricane_tracks.csv", delimiter=",", dtype=str)

P=data[1:,1]
WS=data[1:,2]
labels = data[1:,3]

ls = [float(i) for i in P if i.strip() != '']
Ls = [float(j) for j in WS if j.strip() != '']

print(ls[:5])
print(Ls[:5])

assert mB_to_Pa(5) == 500
assert round(kt_to_metric(150)) == 77

pressure_Pa = [mB_to_Pa(p) for p in ls]   # Pressure in Pascals
wind_ms = [kt_to_metric(v) for v in Ls]   # Wind speed in m/s
print(pressure_Pa)
print(wind_ms)

N = len(pressure_Pa)  
hours = np.linspace(0, 6 * (N - 1), N) 
print("Hours:", hours)


# Plot wind speed vs time
plt.figure(figsize=(10, 5))
plt.plot(hours, wind_ms, color="blue")
plt.xlabel("Time (hours)")
plt.ylabel("Wind Speed (m/s)")
plt.title("Wind Speed vs Time")
plt.grid(True)
plt.savefig("wind_plot.png")
plt.show()

# Plot pressure vs time
plt.figure(figsize=(10, 5))
plt.plot(hours, pressure_Pa, color="red")
plt.xlabel("Time (hours)")
plt.ylabel("Pressure (Pa)")
plt.title("Pressure vs Time")
plt.grid(True)
plt.savefig("pressure_plot.png")
plt.show()
