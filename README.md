# PlateCalc - Food Calorie Estimator using YOLOv8-Seg

PlateCalc estimates the calorie content of a meal from a single food image. It uses a YOLOv8 segmentation model trained on the FoodSeg103 dataset to detect food items, generate segmentation masks, estimate portion sizes, and calculate calories.

## What it does

- Detects food items in an image using YOLOv8-Seg (103 food categories)
- Generates pixel-level segmentation masks for each food
- Estimates portion sizes using OpenCV (connected component analysis for countable items, area-based estimation for region foods)
- Looks up nutritional data from a local database or the USDA FoodData Central API
- Calculates per-item and total meal calories

## Project structure

```
PlateCalc/
├── streamlit_app.py        # main web app
├── portion_estimator.py    # OpenCV portion size estimation
├── calorie_db.py           # nutrition data for 103 food classes
├── usda_api.py             # USDA API integration
├── app.py                  # simple CLI inference script
├── explore.py              # dataset exploration
├── convert_single.py       # single mask to YOLO polygon converter
├── covert_dataset.py       # batch mask converter
├── build_dataset.py        # train/val split + dataset.yaml generation
├── requirements.txt
├── text_images/            # sample test images
└── runs/segment/train-4/   # training outputs (plots, metrics)
    └── weights/best.pt     # trained model (not in repo)
```

## How it works

### Dataset & Training

Used the [FoodSeg103 dataset](https://www.kaggle.com/datasets/ggrill/foodseg103) which has 7118 food images with pixel-level segmentation masks for 103 food categories. The masks are semantic segmentation maps where each pixel value corresponds to a food class.

I converted these to YOLO polygon format by:
1. Extracting binary masks per class from each image
2. Finding contours using `cv2.findContours()`
3. Normalizing the polygon coordinates to 0-1 range
4. Writing YOLO-format label files

Then trained a YOLOv8s-seg model for 100 epochs with batch size 4 at 640px.

### Portion estimation

Two different approaches depending on the food type:

**Countable foods** (eggs, bananas, apples etc): Uses `cv2.connectedComponentsWithStats()` to count how many separate instances are in the mask. Each instance is multiplied by the average weight for that food (eg 1 egg = 60g, 1 banana = 120g).

**Region foods** (rice, pasta, soup etc): Computes the mask area in pixels using contour analysis, then multiplies by a density factor (g/pixel) that varies by food type. Dense foods like meat use a higher factor than light foods like salad.

### Nutrition lookup

The local database (`calorie_db.py`) has calories, protein, carbs and fat per 100g for all 103 FoodSeg103 classes. There's also optional USDA API integration that can fetch live data from the FoodData Central API.

### Calorie calculation

Simple formula: `calories = (estimated_weight * calories_per_100g) / 100`

Applied individually per detected food item, then summed for the total meal.

## Setup

```bash
git clone https://github.com/<your-username>/PlateCalc.git
cd PlateCalc

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
```

You'll need the trained model weights (`best.pt`) placed at `runs/segment/train-4/weights/best.pt`. These aren't in the repo because of size.

To retrain from scratch, download the FoodSeg103 dataset and run: `explore.py` → `covert_dataset.py` → `build_dataset.py` → train with YOLOv8.

## Running

```bash
streamlit run streamlit_app.py
```

Opens at http://localhost:8501. Upload a food image and it'll show detected foods with calorie estimates. You can toggle USDA API usage and adjust the detection confidence threshold in the sidebar.

## Limitations

- Portion estimation is approximate since we're working with 2D images (no depth info)
- The density factors are heuristic-based, not calibrated against real measurements
- Model accuracy depends on similarity to FoodSeg103 training data
- USDA demo API key has a rate limit of ~30 requests/hour
- Only recognizes the 103 food categories in FoodSeg103

## Resources

- [FoodSeg103 Dataset](https://www.kaggle.com/datasets/ggrill/foodseg103)
- [USDA FoodData Central API](https://fdc.nal.usda.gov/api-guide)
- [Image Preprocessing Guide](https://medium.com/@maahip1304/the-complete-guide-to-image-preprocessing-techniques-in-python-dca30804550c)
- [YOLOv8 Segmentation Tutorial](https://www.youtube.com/watch?v=Z-65nqxUdl4)
- [Ultralytics Docs](https://docs.ultralytics.com/)
