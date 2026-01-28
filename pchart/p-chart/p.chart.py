import matplotlib.pyplot as plt
import numpy as np

# Data from the image
boxes = np.arange(1, 26)
defectives = np.array([3, 2, 1, 0, 4, 2, 1, 2, 3, 0, 2, 1, 2, 0, 3, 5, 4, 2, 1, 3, 0, 3, 1, 2, 1])
n = 20  # constant subgroup size

# Calculate p values
p_values = defectives / n

# Control Chart parameters
p_bar = np.sum(defectives) / (n * len(boxes))
sigma_p = np.sqrt((p_bar * (1 - p_bar)) / n)
ucl = p_bar + 3 * sigma_p
lcl = p_bar - 3 * sigma_p
if lcl < 0:
    lcl = 0

# Plotting
plt.figure(figsize=(12, 6))
plt.plot(boxes, p_values, marker='o', linestyle='-', color='b', label='Fraction Defective (p)')
plt.axhline(p_bar, color='g', linestyle='-', label=f'CL (p-bar) = {p_bar:.4f}')
plt.axhline(ucl, color='r', linestyle='--', label=f'UCL = {ucl:.4f}')
plt.axhline(lcl, color='r', linestyle='--', label=f'LCL = {lcl:.4f}')

plt.title('p-Chart for Electric Switches')
plt.xlabel('Box Number')
plt.ylabel('Fraction Defective (p)')
plt.xticks(boxes)
plt.ylim(0, max(ucl, max(p_values)) + 0.05)
plt.legend(loc='upper right')
plt.grid(True, linestyle=':', alpha=0.6)

plt.savefig('p_chart.png')
print(f"p_bar: {p_bar}")
print(f"UCL: {ucl}")
print(f"LCL: {lcl}")
print(f"p_values: {p_values}")