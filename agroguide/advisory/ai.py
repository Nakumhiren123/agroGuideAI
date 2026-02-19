# def get_ai_advice(crop, question, location):

#     crop = crop.lower()
#     question = question.lower()

#     if "yellow" in question:

#         return f"""
# Cause:
# Nitrogen deficiency

# Solution:
# Apply Urea fertilizer

# Fertilizer:
# Urea 50kg per acre

# Steps:
# 1. Apply near root
# 2. Irrigate properly

# Cost:
# ₹500–₹800
# """

#     elif "spots" in question:

#         return f"""
# Cause:
# Fungal infection

# Solution:
# Use fungicide spray

# Fertilizer:
# Carbendazim

# Steps:
# 1. Spray in morning
# 2. Repeat after 7 days

# Cost:
# ₹300–₹600
# """

#     else:

#         return f"""
# General Solution:
# Consult agriculture expert or apply balanced fertilizer.

# Cost:
# ₹500–₹1000
# """

# def get_ai_advice(crop, question, location):

#     crop = crop.lower()
#     question = question.lower()

#     # Cotton advice
#     if crop == "cotton":

#         if "yellow" in question:

#             return f"""
# Crop: Cotton
# Problem: Yellow leaves

# Cause:
# Nitrogen deficiency

# Solution:
# Apply Urea fertilizer

# Steps:
# 1. Apply 50kg Urea per acre
# 2. Irrigate field
# 3. Repeat after 10 days if needed

# Cost:
# ₹500–₹800

# Location considered: {location}
# """

#         elif "spots" in question:

#             return f"""
# Crop: Cotton
# Problem: Leaf spots

# Cause:
# Fungal infection

# Solution:
# Spray Carbendazim fungicide

# Steps:
# 1. Mix 2g per liter water
# 2. Spray on leaves
# 3. Repeat after 7 days

# Cost:
# ₹300–₹600
# """

#     # Wheat advice
#     elif crop == "wheat":

#         if "yellow" in question:

#             return f"""
# Crop: Wheat
# Problem: Yellow leaves

# Cause:
# Nitrogen deficiency

# Solution:
# Apply Urea fertilizer

# Cost:
# ₹400–₹700
# """

#     # General fallback
#     return f"""
# Crop: {crop}
# Problem: {question}

# General Advice:
# Use balanced NPK fertilizer and proper irrigation.

# Cost:
# ₹500–₹1000

# Location: {location}
# """


# Agriculture Knowledge Database (FREE and offline)

# Knowledge database
# AGRI_DATABASE = {

#     # Cotton problems
#     "cotton yellow leaves": {
#         "disease": "Nitrogen Deficiency",
#         "solution": "Apply Urea fertilizer 50kg per acre",
#         "cost": "₹500–₹800"
#     },

#     "cotton leaf spots": {
#         "disease": "Fungal Leaf Spot",
#         "solution": "Spray Carbendazim fungicide 2g per liter",
#         "cost": "₹300–₹600"
#     },

#     "cotton white powder": {
#         "disease": "Powdery Mildew",
#         "solution": "Spray Sulfur fungicide",
#         "cost": "₹400–₹700"
#     },

#     "cotton wilting": {
#         "disease": "Water Stress",
#         "solution": "Increase irrigation and improve soil moisture",
#         "cost": "₹0–₹300"
#     },

#     # Wheat problems
#     "wheat yellow leaves": {
#         "disease": "Nitrogen Deficiency",
#         "solution": "Apply Urea fertilizer",
#         "cost": "₹400–₹700"
#     },

#     "wheat brown spots": {
#         "disease": "Rust Disease",
#         "solution": "Spray Propiconazole fungicide",
#         "cost": "₹500–₹900"
#     },

#     # Rice problems
#     "rice yellow leaves": {
#         "disease": "Nitrogen Deficiency",
#         "solution": "Apply Nitrogen fertilizer",
#         "cost": "₹400–₹800"
#     },

#     "rice leaf blast": {
#         "disease": "Blast Disease",
#         "solution": "Spray Tricyclazole fungicide",
#         "cost": "₹500–₹1000"
#     },

#     # General problems
#     "yellow leaves": {
#         "disease": "Nutrient Deficiency",
#         "solution": "Apply balanced NPK fertilizer",
#         "cost": "₹400–₹900"
#     },

#     "leaf spots": {
#         "disease": "Fungal Infection",
#         "solution": "Spray fungicide",
#         "cost": "₹300–₹700"
#     }

# }


# # AI function
# def get_ai_advice(crop, question, location):

#     crop = crop.lower()
#     question = question.lower()

#     # exact match first
#     key = f"{crop} {question}"

#     if key in AGRI_DATABASE:

#         data = AGRI_DATABASE[key]

#     else:

#         # try partial match
#         data = None

#         for db_key in AGRI_DATABASE:

#             if crop in db_key and any(word in question for word in db_key.split()):

#                 data = AGRI_DATABASE[db_key]
#                 break

#     # if found
#     if data:

#         return f"""
# 🌱 AgroGuide AI Advice

# Crop: {crop}
# Location: {location}

# Problem Detected:
# {data['disease']}

# Solution:
# {data['solution']}

# Estimated Cost:
# {data['cost']}

# Recommendation:
# Apply treatment immediately for best results.
# """

#     # fallback if not found
#     else:

#         return f"""
# 🌱 AgroGuide AI Advice

# Crop: {crop}
# Location: {location}

# Problem:
# {question}

# Solution:
# Apply general NPK fertilizer and consult agriculture expert.

# Estimated Cost:
# ₹500–₹1000
# """


from ml.predict import predict_disease


def get_ai_advice(crop, question, location):
    """
    This function matches views.py call
    views.py sends: crop, question, location
    """

    try:
        # TEMP: using question as image path
        image_path = question

        disease = predict_disease(image_path)

        disease = disease.replace("___", " ").replace("_", " ")

    except Exception as e:

        print("Error:", e)

        disease = "Disease not detected"

    return f"""
🌱 AgroGuide AI Result

Crop: {crop}
Location: {location}

Detected Disease:
{disease}

Solution:
Apply recommended fungicide and proper treatment.
"""