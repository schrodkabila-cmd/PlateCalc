import cv2
import numpy as np
import os
from tqdm import tqdm

# ── Paths ──────────────────────────────────────────────────────────────
BASE    = r"D:\PLATECALC\PlateCalc\data\FoodSeg103"
IMG_DIR = os.path.join(BASE, "Images", "img_dir", "train")
ANN_DIR = os.path.join(BASE, "Images", "ann_dir", "train")

# Output folder for YOLO label .txt files
LABEL_OUT = r"D:\PLATECALC\PlateCalc\data\labels_raw"
os.makedirs(LABEL_OUT, exist_ok=True)

# ── Same converter function from yesterday ─────────────────────────────
def mask_to_yolo_polygons(mask, img_w, img_h):
    yolo_lines = []
    for class_id in np.unique(mask):
        if class_id == 0:
            continue
        binary_mask = (mask == class_id).astype(np.uint8)
        contours, _ = cv2.findContours(
            binary_mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )
        if not contours:
            continue
        largest_contour = max(contours, key=cv2.contourArea)
        if cv2.contourArea(largest_contour) < 100:
            continue
        if len(largest_contour) < 3:
            continue
        points = largest_contour.squeeze()
        if points.ndim != 2:
            continue
        normalised = []
        for point in points:
            x_norm = round(point[0] / img_w, 6)
            y_norm = round(point[1] / img_h, 6)
            normalised.extend([x_norm, y_norm])
        yolo_class_id = class_id - 1
        coords_str = " ".join(map(str, normalised))
        yolo_lines.append(f"{yolo_class_id} {coords_str}")
    return yolo_lines

# ── Run on all images ──────────────────────────────────────────────────
all_images = [f for f in os.listdir(IMG_DIR) if f.endswith(".jpg")]
print(f"Converting {len(all_images)} images...")

skipped = 0
converted = 0

for img_file in tqdm(all_images):
    img_id   = os.path.splitext(img_file)[0]
    ann_path = os.path.join(ANN_DIR, img_id + ".png")
    img_path = os.path.join(IMG_DIR, img_file)

    # Skip if mask doesn't exist
    if not os.path.exists(ann_path):
        skipped += 1
        continue

    # Load mask
    mask = cv2.imread(ann_path, cv2.IMREAD_GRAYSCALE)
    if mask is None:
        skipped += 1
        continue

    img = cv2.imread(img_path)
    if img is None:
        skipped += 1
        continue

    img_h, img_w = mask.shape

    # Convert
    yolo_lines = mask_to_yolo_polygons(mask, img_w, img_h)

    # Skip images where no valid food regions found
    if not yolo_lines:
        skipped += 1
        continue

    # Write label file
    out_path = os.path.join(LABEL_OUT, img_id + ".txt")
    with open(out_path, "w") as f:
        f.write("\n".join(yolo_lines))

    converted += 1

print(f"\nDone.")
print(f"  Converted : {converted}")
print(f"  Skipped   : {skipped}")
print(f"  Labels saved to: {LABEL_OUT}")