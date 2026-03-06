import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create data
x = np.linspace(0, 10, 10)
y = 2.5 * x + np.random.randn(10) * 2  # Linear data with random noise

# Step 2: Define random errors
error = np.random.rand(10) * 1.5  # Random error values

# Step 3: Create error bar plot
plt.errorbar(x, y, yerr=error, fmt='o', color='blue',
             ecolor='lightgray', elinewidth=2, capsize=4, label='Measured Data')

# Step 4: Add labels, title, and grid
plt.title('Visualizing Measurement Errors using Matplotlib')
plt.xlabel('X - Observations')
plt.ylabel('Y - Measured Values')
plt.legend()
plt.grid(True)
plt.show()
