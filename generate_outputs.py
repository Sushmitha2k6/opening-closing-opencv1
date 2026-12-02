import os
import cv2
import numpy as np

os.environ['MPLCONFIGDIR'] = r'C:\Users\LENOVO\.gemini\antigravity\brain\b768dafa-3595-483f-97f3-a6502a8b1ef6\scratch'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

repo_dir = r'C:\Users\LENOVO\.gemini\antigravity\scratch\opening-closing-opencv1'
assets_dir = os.path.join(repo_dir, 'assets')
os.makedirs(assets_dir, exist_ok=True)

img = np.zeros((400, 600), dtype=np.uint8)
cv2.putText(img, "IMAGE PROCESSING", (80, 200),
            cv2.FONT_HERSHEY_SIMPLEX, 1.5, 255, 3)

kernel = np.ones((5, 5), np.uint8)
opening = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
closing = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)

# 1. Original Image
fig, ax = plt.subplots(figsize=(6, 4))
ax.imshow(img, cmap="gray")
ax.set_title("Original")
ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_1_original.png'), bbox_inches='tight', dpi=150)
plt.close()

# 2. Opening Operation
fig, ax = plt.subplots(figsize=(6, 4))
ax.imshow(opening, cmap="gray")
ax.set_title("Opening")
ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_2_opening.png'), bbox_inches='tight', dpi=150)
plt.close()

# 3. Closing Operation
fig, ax = plt.subplots(figsize=(6, 4))
ax.imshow(closing, cmap="gray")
ax.set_title("Closing")
ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_3_closing.png'), bbox_inches='tight', dpi=150)
plt.close()

print("All opening and closing outputs generated successfully!")
