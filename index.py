import  matplotlib.pyplot as plt
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"] 
temperature = [22, 24, 20, 23, 25, 27, 26] 
plt.plot(days, temperature, marker='o', linestyle='-', linewidth=2, color='blue') 
plt.xlabel("Days of the Week") 
plt.ylabel("Temperature (°C)") 
plt.title("Temperature Variation Over a Week") 
plt.grid(True) 
plt.show()