import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# ── Paths ──────────────────────────────────────────────────────────────
BASE    = r"D:\PLATECALC\PlateCalc\data\FoodSeg103"
IMG_DIR = os.path.join(BASE, "Images", "img_dir", "train")
ANN_DIR = os.path.join(BASE, "Images", "ann_dir", "train")

# ── We'll work on just this one image ──────────────────────────────────
IMG_ID  = "00000000"
img_path = os.path.join(IMG_DIR, IMG_ID + ".jpg")
ann_path = os.path.join(ANN_DIR, IMG_ID + ".png")

# ── Load image and mask ─────────────────────────────────────────────────
img  = cv2.imread(img_path)
mask = cv2.imread(ann_path, cv2.IMREAD_GRAYSCALE)

img_h, img_w = mask.shape  # height=384, width=512

print(f"Image size: {img_w} x {img_h}")
print(f"Classes in this mask: {np.unique(mask)}")

# ── The conversion function ─────────────────────────────────────────────
def mask_to_yolo_polygons(mask, img_w, img_h):
    """
    Takes a full segmentation mask and converts each food region
    into a normalised polygon for YOLO.
    
    Returns a list of strings, one per food region:
    "class_id x1 y1 x2 y2 x3 y3 ..."
    """
    yolo_lines = []
    
    unique_ids = np.unique(mask)
    
    for class_id in unique_ids:
        
        # Skip background (class 0)
        if class_id == 0:
            continue
        
        # Step 1: Extract binary mask for just this class
        # binary_mask is True where this food is, False everywhere else
        binary_mask = (mask == class_id).astype(np.uint8)
        # binary_mask looks like:
        # 0 0 0 0 0 0
        # 0 1 1 1 0 0
        # 0 1 1 1 0 0  ← 1s show where "rice" is
        # 0 0 0 0 0 0
        
        # Step 2: Find the contour (boundary outline) of this region
        # RETR_EXTERNAL = only outer boundary, ignore holes inside
        # CHAIN_APPROX_SIMPLE = compress straight lines to just endpoints
        contours, _ = cv2.findContours(
            binary_mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )
        
        if not contours:
            continue  # no contour found, skip
        
        # Step 3: If multiple contours, take the largest one (by area)
        # Small ones are usually just noise
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Skip if contour is too small (less than 100 pixels² = noise)
        if cv2.contourArea(largest_contour) < 100:
            continue
        
        # Skip if contour has fewer than 3 points (can't make a polygon)
        if len(largest_contour) < 3:
            continue
        
        # Step 4: Flatten contour points and normalise to 0-1
        # largest_contour shape is (N, 1, 2) — squeeze to (N, 2)
        points = largest_contour.squeeze()
        
        # Normalise: divide x by image width, y by image height
        normalised = []
        for point in points:
            x_norm = point[0] / img_w  # 0.0 to 1.0
            y_norm = point[1] / img_h  # 0.0 to 1.0
            normalised.extend([round(x_norm, 6), round(y_norm, 6)])
        
        # Step 5: YOLO class IDs start at 0, FoodSeg103 starts at 1
        # So subtract 1 from class_id
        yolo_class_id = class_id - 1
        
        # Build the line: "class_id x1 y1 x2 y2 ..."
        coords_str = " ".join(map(str, normalised))
        line = f"{yolo_class_id} {coords_str}"
        yolo_lines.append(line)
        
        print(f"  Class {class_id} → YOLO class {yolo_class_id}: {len(points)} polygon points")
    
    return yolo_lines

# ── Run the converter on our single image ──────────────────────────────
print("\nConverting mask to YOLO polygons...")
yolo_lines = mask_to_yolo_polygons(mask, img_w, img_h)

print(f"\nGenerated {len(yolo_lines)} YOLO label lines")
print("\nFirst label line (truncated):")
print(yolo_lines[0][:80] + "...")

# ── Visualise: draw the polygons back on the image to verify ───────────
# If the polygons look right on the image, our converter is correct
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_drawn = img_rgb.copy()

colours = [(255,0,0), (0,255,0), (0,0,255), (255,255,0), (255,0,255)]

for i, line in enumerate(yolo_lines):
    parts = line.split()
    coords = list(map(float, parts[1:]))
    
    # Convert normalised coords back to pixel coords for drawing
    points = []
    for j in range(0, len(coords), 2):
        x = int(coords[j]   * img_w)
        y = int(coords[j+1] * img_h)
        points.append([x, y])
    
    points = np.array(points, dtype=np.int32)
    colour = colours[i % len(colours)]
    cv2.polylines(img_drawn, [points], isClosed=True, color=colour, thickness=2)

# Show original vs polygon outlines
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].imshow(img_rgb);    axes[0].set_title("Original"); axes[0].axis("off")
axes[1].imshow(img_drawn);  axes[1].set_title("Polygon outlines drawn back"); axes[1].axis("off")
plt.tight_layout()
plt.savefig("polygon_verify.png", dpi=150)
plt.show()
print("\nSaved as polygon_verify.png")