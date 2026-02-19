# # Disease treatment database

# TREATMENT_DB = {

#     "Tomato Early blight":
#     "Spray Mancozeb fungicide every 7–10 days. Remove infected leaves.",

#     "Tomato Late blight":
#     "Spray Copper fungicide immediately. Avoid overhead irrigation.",

#     "Tomato healthy":
#     "Your plant is healthy. Continue proper watering and fertilization.",

#     "Potato Early blight":
#     "Use Mancozeb or Chlorothalonil fungicide. Remove infected leaves.",

#     "Potato Late blight":
#     "Spray Metalaxyl fungicide immediately. Improve air circulation.",

#     "Potato healthy":
#     "Your plant is healthy. Maintain proper soil nutrition.",

#     "Tomato Leaf Mold":
#     "Use Chlorothalonil fungicide and improve air ventilation.",

#     "Tomato Septoria leaf spot":
#     "Spray fungicide and remove infected leaves.",

#     "Tomato Leaf Curl Virus":
#     "Control whiteflies using insecticide like Imidacloprid."

# }


# def get_treatment(disease):

#     # Clean disease name
#     disease = disease.strip()

#     if disease in TREATMENT_DB:

#         return TREATMENT_DB[disease]

#     else:

#         return "Consult agriculture expert for proper treatment."

# Complete treatment database for PlantVillage dataset

TREATMENT_DB = {

# ================= APPLE =================

"Apple scab":
"Spray fungicides like Captan or Mancozeb. Remove infected leaves and improve air circulation.",

"Apple Black rot":
"Prune infected branches and apply fungicide like Myclobutanil.",

"Apple Cedar apple rust":
"Apply sulfur-based fungicide and remove infected plant parts.",

"Apple healthy":
"No disease detected. Maintain proper fertilization and watering.",


# ================= CORN =================

"Corn Cercospora leaf spot Gray leaf spot":
"Apply foliar fungicides and rotate crops.",

"Corn Common rust":
"Use resistant varieties and apply fungicide if severe.",

"Corn Northern Leaf Blight":
"Apply fungicide and practice crop rotation.",

"Corn healthy":
"No treatment needed. Maintain soil health.",


# ================= POTATO =================

"Potato Early blight":
"Apply Mancozeb or Chlorothalonil fungicide.",

"Potato Late blight":
"Apply Metalaxyl fungicide immediately.",

"Potato healthy":
"No disease detected.",


# ================= TOMATO =================

"Tomato Early blight":
"Apply Mancozeb fungicide and remove infected leaves.",

"Tomato Late blight":
"Apply Copper fungicide immediately.",

"Tomato Leaf Mold":
"Use Chlorothalonil fungicide.",

"Tomato Septoria leaf spot":
"Spray Mancozeb or Chlorothalonil fungicide.",

"Tomato Spider mites Two spotted spider mite":
"Spray insecticidal soap or neem oil.",

"Tomato Target Spot":
"Apply fungicide and avoid overhead watering.",

"Tomato Yellow Leaf Curl Virus":
"Control whiteflies using Imidacloprid.",

"Tomato Mosaic virus":
"Remove infected plants and disinfect tools.",

"Tomato Bacterial spot":
"Apply copper-based bactericide.",

"Tomato healthy":
"No disease detected.",


# ================= GRAPE =================

"Grape Black rot":
"Apply fungicide like Mancozeb.",

"Grape Esca Black Measles":
"Remove infected vines.",

"Grape Leaf blight":
"Apply fungicide and improve airflow.",

"Grape healthy":
"No treatment needed.",


# ================= PEACH =================

"Peach Bacterial spot":
"Apply copper fungicide.",

"Peach healthy":
"No treatment needed.",


# ================= PEPPER =================

"Pepper bell Bacterial spot":
"Apply copper fungicide.",

"Pepper bell healthy":
"No disease detected.",


# ================= STRAWBERRY =================

"Strawberry Leaf scorch":
"Remove infected leaves and apply fungicide.",

"Strawberry healthy":
"No disease detected.",


# ================= CHERRY =================

"Cherry Powdery mildew":
"Apply sulfur fungicide.",

"Cherry healthy":
"No treatment needed.",


# ================= GENERAL =================

"healthy":
"No disease detected. Plant is healthy."

}


def get_treatment(disease):

    disease = disease.replace("___", " ").replace("_", " ").strip()

    for key in TREATMENT_DB:

        if key.lower() in disease.lower():

            return TREATMENT_DB[key]

    return "Apply appropriate fungicide and consult agriculture expert."