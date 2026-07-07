"""
Portion size estimation using OpenCV mask processing.

Two approaches:
1. Connected component analysis - for countable foods (eggs, bananas etc)
   counts individual instances and multiplies by avg weight per piece
2. Area-based estimation - for region foods (rice, curry etc)
   uses mask pixel area * density factor to get approx weight
"""

import cv2
import numpy as np
from calorie_db import COUNTABLE_FOODS, AVG_WEIGHT, DENSITY_FACTOR, DEFAULT_DENSITY_FACTOR

MIN_COMPONENT_AREA = 50   # min pixels for a connected component
MIN_MASK_AREA = 100        # min total mask area to bother processing


def count_instances(binary_mask):
    """
    Use connected component analysis to count how many separate
    pieces of food are in the mask (eg 3 eggs, 2 bananas).
    Returns (count, list of component info dicts).
    """
    if binary_mask.dtype != np.uint8:
        binary_mask = binary_mask.astype(np.uint8)

    _, thresh = cv2.threshold(binary_mask, 127, 255, cv2.THRESH_BINARY)

    # connectedComponentsWithStats gives us:
    # - num_labels (including background as label 0)
    # - label matrix
    # - stats matrix (x, y, w, h, area for each label)
    # - centroids
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(
        thresh, connectivity=8
    )

    components = []
    for i in range(1, num_labels):  # skip background (0)
        area = stats[i, cv2.CC_STAT_AREA]
        if area < MIN_COMPONENT_AREA:
            continue  # too small, probably noise

        components.append({
            "area": int(area),
            "centroid": (
                round(centroids[i][0], 1),
                round(centroids[i][1], 1),
            ),
            "bbox": (
                int(stats[i, cv2.CC_STAT_LEFT]),
                int(stats[i, cv2.CC_STAT_TOP]),
                int(stats[i, cv2.CC_STAT_WIDTH]),
                int(stats[i, cv2.CC_STAT_HEIGHT]),
            ),
        })

    return len(components), components


def compute_mask_area(binary_mask):
    """Get the total area of the mask using contours for cleaner measurement."""
    if binary_mask.dtype != np.uint8:
        binary_mask = binary_mask.astype(np.uint8)

    _, thresh = cv2.threshold(binary_mask, 127, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return int(np.sum(thresh > 0))

    return int(sum(cv2.contourArea(c) for c in contours))


def estimate_weight(food_name, mask_tensor):
    """
    Main function - estimate weight in grams from the food name + mask.

    For countable foods: count instances * avg weight per piece
    For everything else: mask area * density factor
    """
    food_name = food_name.lower().strip()

    # convert torch tensor to numpy if needed
    if hasattr(mask_tensor, "cpu"):
        mask_np = mask_tensor.cpu().numpy()
    else:
        mask_np = np.array(mask_tensor)

    # convert 0/1 float mask to 0/255 uint8
    if mask_np.max() <= 1.0:
        mask_uint8 = (mask_np * 255).astype(np.uint8)
    else:
        mask_uint8 = mask_np.astype(np.uint8)

    mask_area = compute_mask_area(mask_uint8)

    if mask_area < MIN_MASK_AREA:
        return {
            "weight_grams": 0,
            "method": "too_small",
            "mask_area": mask_area,
            "instance_count": None,
            "components": None,
            "density_factor": None,
        }

    # --- countable foods: use connected components ---
    if food_name in COUNTABLE_FOODS:
        count, components = count_instances(mask_uint8)

        if count == 0:
            count = 1
            components = [{"area": mask_area, "centroid": (0, 0), "bbox": (0, 0, 0, 0)}]

        avg_wt = AVG_WEIGHT.get(food_name, 50)
        weight = count * avg_wt

        return {
            "weight_grams": round(weight, 1),
            "method": "connected_components",
            "mask_area": mask_area,
            "instance_count": count,
            "components": components,
            "density_factor": None,
        }

    # --- region foods: area * density factor ---
    density = DENSITY_FACTOR.get(food_name, DEFAULT_DENSITY_FACTOR)
    weight = mask_area * density

    return {
        "weight_grams": round(weight, 1),
        "method": "area_based",
        "mask_area": mask_area,
        "instance_count": None,
        "components": None,
        "density_factor": density,
    }
