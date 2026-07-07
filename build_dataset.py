import os
import shutil
import random
from tqdm import tqdm

# ── Paths ──────────────────────────────────────────────────────────────
BASE     = r"D:\PLATECALC\PlateCalc\data\FoodSeg103"
IMG_DIR  = os.path.join(BASE, "Images", "img_dir", "train")
LABEL_DIR = r"D:\PLATECALC\PlateCalc\data\labels_raw"

# YOLO dataset output folders
YOLO_BASE  = r"D:\PLATECALC\PlateCalc\data\yolo_dataset"

TRAIN_IMG  = os.path.join(YOLO_BASE, "images", "train")
VAL_IMG    = os.path.join(YOLO_BASE, "images", "val")
TRAIN_LBL  = os.path.join(YOLO_BASE, "labels", "train")
VAL_LBL    = os.path.join(YOLO_BASE, "labels", "val")

# Create all folders
for folder in [TRAIN_IMG, VAL_IMG, TRAIN_LBL, VAL_LBL]:
    os.makedirs(folder, exist_ok=True)

# ── Get all image IDs that have a label file ───────────────────────────
all_ids = []
for f in os.listdir(LABEL_DIR):
    if f.endswith(".txt"):
        img_id = os.path.splitext(f)[0]
        img_path = os.path.join(IMG_DIR, img_id + ".jpg")
        if os.path.exists(img_path):
            all_ids.append(img_id)

print(f"Total valid image-label pairs: {len(all_ids)}")

# ── Shuffle and split 80% train, 20% val ──────────────────────────────
random.seed(42)
random.shuffle(all_ids)

split = int(0.8 * len(all_ids))
train_ids = all_ids[:split]
val_ids   = all_ids[split:]

print(f"Train: {len(train_ids)}, Val: {len(val_ids)}")

# ── Copy files into YOLO structure ────────────────────────────────────
print("\nCopying train files...")
for img_id in tqdm(train_ids):
    shutil.copy(os.path.join(IMG_DIR,   img_id + ".jpg"), os.path.join(TRAIN_IMG, img_id + ".jpg"))
    shutil.copy(os.path.join(LABEL_DIR, img_id + ".txt"), os.path.join(TRAIN_LBL, img_id + ".txt"))

print("Copying val files...")
for img_id in tqdm(val_ids):
    shutil.copy(os.path.join(IMG_DIR,   img_id + ".jpg"), os.path.join(VAL_IMG, img_id + ".jpg"))
    shutil.copy(os.path.join(LABEL_DIR, img_id + ".txt"), os.path.join(VAL_LBL, img_id + ".txt"))

# ── Load category names for the yaml ──────────────────────────────────
CAT_FILE = os.path.join(BASE, "category_id.txt")
categories = {}
with open(CAT_FILE, "r") as f:
    for line in f:
        line = line.strip()
        if line:
            parts = line.split()
            cat_id = int(parts[0])
            cat_name = " ".join(parts[1:])
            categories[cat_id] = cat_name

# Remove background (class 0), keep 1-103
food_classes = [categories[i] for i in sorted(categories.keys()) if i != 0]
print(f"\nNumber of food classes: {len(food_classes)}")

# ── Write dataset.yaml ─────────────────────────────────────────────────
yaml_path = os.path.join(YOLO_BASE, "dataset.yaml")
with open(yaml_path, "w") as f:
    f.write(f"path: {YOLO_BASE}\n")
    f.write(f"train: images/train\n")
    f.write(f"val: images/val\n")
    f.write(f"\n")
    f.write(f"nc: {len(food_classes)}\n")
    f.write(f"\n")
    f.write(f"names:\n")
    for name in food_classes:
        f.write(f"  - {name}\n")

print(f"dataset.yaml written to: {yaml_path}")
print("\nAll done! YOLO dataset ready.")