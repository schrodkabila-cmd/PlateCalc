import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import plotly.express as px

from calorie_db import NUTRITION_DB
from portion_estimator import estimate_weight
from usda_api import get_nutrition, clear_cache

# --- page config ---
st.set_page_config(
    page_title="PlateCalc - Food Calorie Estimator",
    page_icon="🍽️",
    layout="wide",
)

# load model once
@st.cache_resource
def load_model():
    return YOLO("runs/segment/train-4/weights/best.pt")

model = load_model()

# --- sidebar ---
with st.sidebar:
    st.title("🍽️ PlateCalc")
    st.caption("AI-Powered Food Calorie Estimator")
    st.divider()

    st.subheader("Settings")

    conf_threshold = st.slider(
        "Detection Confidence",
        min_value=0.1, max_value=0.9,
        value=0.25, step=0.05,
    )

    use_usda_api = st.checkbox(
        "Use USDA API for Nutrition",
        value=False,
        help="Fetches live data from USDA FoodData Central. Falls back to local DB if it fails.",
    )

    if use_usda_api:
        st.info("Using USDA FoodData Central API")
    else:
        st.info("Using local nutrition database")

    st.divider()
    st.subheader("About")
    st.markdown(
        """
        **PlateCalc** uses YOLOv8 Segmentation trained on
        the FoodSeg103 dataset (103 food classes) to detect
        food items and estimate calories.

        **Estimation methods:**
        - Connected Components for countable foods
        - Area-based estimation for region foods
        """
    )

# --- main ---
st.title("🍽️ PlateCalc")
st.markdown("Upload a food image to get calorie estimates for each detected item.")

uploaded_file = st.file_uploader(
    "Upload a food image",
    type=["jpg", "jpeg", "png"],
)

if uploaded_file:
    image = Image.open(uploaded_file)

    with st.spinner("Analyzing food..."):
        results = model(image, conf=conf_threshold)

    # show uploaded image and segmentation side by side
    col_img, col_seg = st.columns(2)
    with col_img:
        st.subheader("Uploaded Image")
        st.image(image, use_container_width=True)

    with col_seg:
        st.subheader("Segmentation Result")
        for r in results:
            if r.masks is not None:
                st.image(r.plot(), use_container_width=True)
            else:
                st.warning("No food items detected.")

    st.divider()

    # process detections
    total_cal = 0.0
    total_pro = 0.0
    total_carb = 0.0
    total_fat = 0.0
    food_items = []

    for r in results:
        if r.masks is None:
            continue

        for cls_id, conf, mask in zip(
            r.boxes.cls.tolist(),
            r.boxes.conf.tolist(),
            r.masks.data,
        ):
            food_name = model.names[int(cls_id)]

            # portion estimation
            weight_info = estimate_weight(food_name, mask)
            est_weight = weight_info["weight_grams"]

            if est_weight <= 0:
                continue

            # nutrition lookup
            nutrition, source = get_nutrition(food_name.lower(), use_api=use_usda_api)

            # calorie calculation
            cal = (est_weight * nutrition["calories"]) / 100
            pro = (est_weight * nutrition["protein"]) / 100
            carb = (est_weight * nutrition["carbs"]) / 100
            fat = (est_weight * nutrition["fat"]) / 100

            total_cal += cal
            total_pro += pro
            total_carb += carb
            total_fat += fat

            food_items.append({
                "name": food_name.title(),
                "calories": cal, "protein": pro,
                "carbs": carb, "fat": fat,
                "weight": est_weight, "confidence": conf,
                "method": weight_info["method"],
                "mask_area": weight_info["mask_area"],
                "instance_count": weight_info["instance_count"],
                "density_factor": weight_info["density_factor"],
                "source": source,
                "per_100g": nutrition,
            })

    # --- per-food details ---
    if food_items:
        st.subheader("Detected Food Items")

        for i, item in enumerate(food_items):
            with st.expander(
                f"**{item['name']}** — {item['calories']:.0f} kcal · "
                f"{item['weight']:.0f}g · Conf: {item['confidence']*100:.1f}%",
                expanded=(i == 0),
            ):
                c1, c2, c3 = st.columns(3)
                with c1:
                    st.metric("Calories", f"{item['calories']:.0f} kcal")
                    st.metric("Est. Weight", f"{item['weight']:.0f} g")
                with c2:
                    st.metric("Protein", f"{item['protein']:.1f} g")
                    st.metric("Carbs", f"{item['carbs']:.1f} g")
                with c3:
                    st.metric("Fat", f"{item['fat']:.1f} g")
                    st.metric("Confidence", f"{item['confidence']*100:.1f}%")

                # show estimation details
                st.markdown("---")
                st.markdown("**Estimation Details**")
                dc1, dc2 = st.columns(2)
                with dc1:
                    if item["method"] == "connected_components":
                        st.markdown("**Method:** Connected Components (Countable)")
                    else:
                        st.markdown("**Method:** Area-Based (Region)")
                    st.markdown(f"**Mask Area:** {item['mask_area']:,} px")
                    st.markdown(f"**Nutrition Source:** {item['source']}")
                with dc2:
                    if item["instance_count"] is not None:
                        st.markdown(f"**Instances:** {item['instance_count']}")
                    if item["density_factor"] is not None:
                        st.markdown(f"**Density Factor:** {item['density_factor']} g/px")
                    nut = item["per_100g"]
                    st.markdown(
                        f"**Per 100g:** {nut['calories']} kcal, "
                        f"{nut['protein']}g P, {nut['carbs']}g C, {nut['fat']}g F"
                    )

        st.divider()

        # --- meal summary ---
        st.header("Meal Summary")
        s1, s2, s3, s4 = st.columns(4)
        s1.metric("Total Calories", f"{total_cal:.0f} kcal")
        s2.metric("Total Protein", f"{total_pro:.1f} g")
        s3.metric("Total Carbs", f"{total_carb:.1f} g")
        s4.metric("Total Fat", f"{total_fat:.1f} g")

        st.divider()

        # --- charts ---
        ch1, ch2 = st.columns(2)

        with ch1:
            st.subheader("Macronutrient Breakdown")
            fig_pie = px.pie(
                values=[total_pro, total_carb, total_fat],
                names=["Protein", "Carbs", "Fat"],
                color_discrete_sequence=["#FF6B6B", "#4ECDC4", "#FFE66D"],
                hole=0.4,
            )
            fig_pie.update_traces(textposition="inside", textinfo="percent+label")
            fig_pie.update_layout(showlegend=False, margin=dict(t=20, b=20, l=20, r=20), height=350)
            st.plotly_chart(fig_pie, use_container_width=True)

        with ch2:
            st.subheader("Calories by Item")
            fig_bar = px.bar(
                x=[f["name"] for f in food_items],
                y=[f["calories"] for f in food_items],
                labels={"x": "Food", "y": "Calories (kcal)"},
                color=[f["calories"] for f in food_items],
                color_continuous_scale="YlOrRd",
            )
            fig_bar.update_layout(showlegend=False, coloraxis_showscale=False,
                                  margin=dict(t=20, b=20, l=20, r=20), height=350)
            st.plotly_chart(fig_bar, use_container_width=True)

    else:
        st.warning("No food items detected. Try lowering the confidence threshold in the sidebar.")

else:
    # landing page
    st.info("Upload a food image above to get started. The model can detect 103 food categories.")

    st.markdown("### How it works")
    c1, c2, c3, c4 = st.columns(4)
    c1.markdown("**1. Upload**\n\nUpload a photo of your meal")
    c2.markdown("**2. Detect**\n\nYOLOv8 detects & segments foods")
    c3.markdown("**3. Estimate**\n\nOpenCV estimates portion sizes")
    c4.markdown("**4. Calculate**\n\nCalories computed per food item")