from ultralytics import YOLO

# Load model
model = YOLO("runs/segment/train-4/weights/best.pt")

# Load class names
with open("data/FoodSeg103/category_id.txt", "r") as f:
    classes = [line.strip() for line in f]

# Calories per pixel (dummy values for now)
CALORIES_PER_PIXEL = {
    "pizza": 0.020,
    "hamburg": 0.025,
    "salad": 0.005,
    "rice": 0.008,
    "noodles": 0.010,
}

# Predict
results = model(
    "text_images/pngtree-authentic-italian-pizza-with-cheese-and-fresh-vegetable-toppings-png-image_14714611.png"
)

# Process results
for r in results:

    if r.masks is None:
        print("No food detected.")
        continue

    for cls_id, conf, mask in zip(
        r.boxes.cls.tolist(),
        r.boxes.conf.tolist(),
        r.masks.data
    ):

        food_name = classes[int(cls_id)]

        area = mask.sum().item()

        calories = area * CALORIES_PER_PIXEL.get(
            food_name,
            0.01
        )

        print(f"\nFood: {food_name}")
        print(f"Confidence: {conf:.2f}")
        print(f"Mask area: {area:.0f} pixels")
        print(f"Estimated calories: {calories:.0f}")