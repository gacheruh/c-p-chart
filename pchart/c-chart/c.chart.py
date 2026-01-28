import matplotlib.pyplot as plt
import numpy as np

# Data from the second image (Match boxes)
samples = np.arange(1, 23)
defects = np.array([5, 7, 8, 4, 2, 5, 7, 3, 0, 2, 4, 9, 6, 7, 3, 5, 1, 4, 5, 6, 3, 12])

# Calculate c-bar
c_bar = np.mean(defects)

# Calculate Control Limits
ucl = c_bar + 3 * np.sqrt(c_bar)
lcl = c_bar - 3 * np.sqrt(c_bar)
if lcl < 0:
    lcl = 0

# Plotting
plt.figure(figsize=(12, 6))
plt.plot(samples, defects, marker='o', linestyle='-', color='purple', label='Number of Defects (c)')
plt.axhline(c_bar, color='green', linestyle='-', label=f'CL (c-bar) = {c_bar:.3f}')
plt.axhline(ucl, color='red', linestyle='--', label=f'UCL = {ucl:.3f}')
plt.axhline(lcl, color='red', linestyle='--', label=f'LCL = {lcl:.3f}')

# Highlight out of control point
plt.annotate('Out of Control', xy=(22, 12), xytext=(18, 11),
             arrowprops=dict(facecolor='black', shrink=0.05),
             fontsize=10, color='red')

plt.title('c-Chart for Match Box Defects')
plt.xlabel('Sample Number')
plt.ylabel('Number of Defects (c)')
plt.xticks(samples)
plt.ylim(0, max(ucl, max(defects)) + 2)
plt.legend(loc='upper left')
plt.grid(True, linestyle=':', alpha=0.6)

plt.savefig('c_chart.png')

print(f"c_bar: {c_bar}")
print(f"UCL: {ucl}")
print(f"LCL: {lcl}")