import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create sample data
##x = np.linspace(0, 10, 100)
##y1 = np.sin(x)
##y2 = np.cos(x)
##
### Step 2: Plot with labels
##plt.plot(x, y1, label='Sine Wave', color='blue')
##plt.plot(x, y2, label='Cosine Wave', color='orange')
##
### Step 3: Add title, labels, and legend
##plt.title('Sine and Cosine Waves')
##plt.xlabel('X - Angle (radians)')
##plt.ylabel('Y - Amplitude')
##plt.legend(loc='upper right')   # Display legend
##plt.grid(True)
##plt.show()


##x = np.random.rand(50)
##y = np.random.rand(50)
##colors = np.random.rand(50)
##
### Step 2: Create scatter plot with color mapping
##scatter = plt.scatter(x, y, c=colors, cmap='viridis')
##
### Step 3: Add colorbar
##plt.colorbar(scatter, label='Color Scale')
##
### Step 4: Add title and labels
##plt.title('Scatter Plot with Colorbar')
##plt.xlabel('X Values')
##plt.ylabel('Y Values')
##plt.show()



x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y, color='purple')
plt.title('Sine Function with Annotation')
plt.xlabel('X Values')
plt.ylabel('sin(X)')

# Add annotation with an arrow
plt.annotate('Peak Point',
     xy=(1.57, 1),              # Point to annotate (x, y)
     xytext=(3, 1.2),           # Text position
     arrowprops=dict(facecolor='black', shrink=0.05))

plt.grid(True)
plt.show()
