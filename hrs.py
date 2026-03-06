# Import the required libraries
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Generate random data
# Creating random distributions for X and Y
X = np.random.rand(50)  # 50 random values between 0 and 1 for X-axis
Y = np.random.rand(50)  # 50 random values between 0 and 1 for Y-axis

### Step 2: Plot the scatter graph
plt.scatter(X, Y, color='blue', label='Filled Circles')
plt.title('Scatter Plot of Random Distribution')
plt.xlabel('X - Random Values')
plt.ylabel('Y - Random Values')
plt.grid(True)
plt.legend()
plt.show()


# Step 3: Scatter plot with empty circles

# Generate new random values for variety
X2 = np.random.rand(50)
Y2 = np.random.rand(50)

### Create scatter plot with empty circles
plt.scatter(X2, Y2, facecolors='none', edgecolors='red', marker='o', label='Empty Circles')
plt.title('Scatter Plot with Empty Circles')
plt.xlabel('X - Random Values')
plt.ylabel('Y - Random Values')
plt.grid(True)
plt.legend()
plt.show()


