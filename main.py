
import matplotlib

# Use a non-interactive backend to save graphs without Tkinter
matplotlib.use("Agg")

import matplotlib.pyplot as plt


# STEP 1: Calculate trapped rainwater using Two Pointers
def trap(height):
    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0
    water = 0

    while left < right:

        if height[left] < height[right]:

            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]

            left += 1

        else:

            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]

            right -= 1

    return water


# STEP 2: Sample building heights
heights = [4, 2, 0, 3, 2, 5]


# STEP 3: Calculate total trapped water
total_water = trap(heights)


# STEP 4: Calculate trapped water at each position
water_levels = []

for i in range(len(heights)):

    left_max = max(heights[:i + 1])
    right_max = max(heights[i:])

    water_level = min(left_max, right_max)
    trapped = water_level - heights[i]

    water_levels.append(trapped)


# STEP 5: Create the visualization
x = list(range(len(heights)))

plt.figure(figsize=(10, 6))

# Draw buildings
plt.bar(
    x,
    heights,
    color="gray",
    label="Buildings"
)

# Draw trapped rainwater
plt.bar(
    x,
    water_levels,
    bottom=heights,
    color="deepskyblue",
    label="Trapped Rainwater"
)


# STEP 6: Add graph labels
plt.xlabel("Building Position")
plt.ylabel("Building Height")
plt.title("Rainwater Trapping Visualizer")

plt.xticks(x)
plt.legend()

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)


# STEP 7: Display total trapped water
plt.text(
    0.5,
    0.95,
    f"Total Trapped Rainwater: {total_water} Units",
    transform=plt.gca().transAxes,
    ha="center",
    fontsize=12
)


# STEP 8: Save the graph
plt.tight_layout()

plt.savefig(
    "rainwater_visualization.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# STEP 9: Display results
print("====================================")
print("     RAINWATER TRAPPING RESULTS")
print("====================================")

print("Building Heights:", heights)
print("Water at Each Position:", water_levels)
print("Total Trapped Rainwater:", total_water)

print("\nVisualization saved successfully!")
