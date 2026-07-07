import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# ── Paths ──────────────────────────────────────────────────────────────
BASE    = r"D:\PLATECALC\PlateCalc\data\FoodSeg103"
IMG_DIR = os.path.join(BASE, "Images", "img_dir", "train")
ANN_DIR = os.path.join(BASE, "Images", "ann_dir", "train")
CAT_FILE = os.path.join(BASE, "category_id.txt")

# ── Load category names ─────────────────────────────────────────────────
categories = {}
with open(CAT_FILE, "r") as f:
    for line in f:
        line = line.strip()
        if line:
            parts = line.split()
            cat_id = int(parts[0])
            cat_name = " ".join(parts[1:])
            categories[cat_id] = cat_name

print(f"Total categories: {len(categories)}")
print("First 10:", list(categories.items())[:10])

# ── Pick one image to explore ───────────────────────────────────────────
all_images = [f for f in os.listdir(IMG_DIR) if f.endswith(".jpg")]
print(f"\nTotal training images: {len(all_images)}")
print("First image file:", all_images[0])

# Load the first image
img_file = all_images[0]
img_id   = os.path.splitext(img_file)[0]  # "00000000"

img_path = os.path.join(IMG_DIR, img_file)
ann_path = os.path.join(ANN_DIR, img_id + ".png")

# Read image
img     = cv2.imread(img_path)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Read mask as grayscale — each pixel = class ID
mask = cv2.imread(ann_path, cv2.IMREAD_GRAYSCALE)

print(f"\nImage shape: {img.shape}")        # (height, width, 3)
print(f"Mask shape:  {mask.shape}")         # (height, width)
print(f"Unique class IDs in mask: {np.unique(mask)}")

# ── Print which foods are in this image ────────────────────────────────
print("\nFoods detected in this image:")
for class_id in np.unique(mask):
    if class_id == 0:
        print("  0 → background")
    else:
        print(f"  {class_id} → {categories.get(class_id, 'unknown')}")

# ── Coloured mask overlay ───────────────────────────────────────────────
coloured_mask = np.zeros_like(img_rgb)
np.random.seed(42)
for class_id in np.unique(mask):
    if class_id == 0:
        continue
    colour = np.random.randint(50, 255, size=3)
    coloured_mask[mask == class_id] = colour

# Blend original image + coloured mask at 60/40 opacity
overlay = cv2.addWeighted(img_rgb, 0.6, coloured_mask, 0.4, 0)

# ── Plot ────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
axes[0].imshow(img_rgb);               axes[0].set_title("Original Image"); axes[0].axis("off")
axes[1].imshow(mask, cmap="tab20");    axes[1].set_title("Raw Mask");       axes[1].axis("off")
axes[2].imshow(overlay);              axes[2].set_title("Overlay");         axes[2].axis("off")
plt.tight_layout()
plt.savefig("explore_output.png", dpi=150)
plt.show()
print("\nSaved as explore_output.png")