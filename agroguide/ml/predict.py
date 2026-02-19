import numpy as np
import cv2
import tensorflow as tf
import os

# Image size (same as training)
IMG_SIZE = 128

# Dataset path (VERY IMPORTANT)
DATASET_PATH = "ml/dataset/PlantVillage"

# Load trained model
model = tf.keras.models.load_model("ml/plant_disease_model.h5")

# Get class names from folder names
class_names = sorted(os.listdir(DATASET_PATH))


def predict_disease(image_path):

    # Read image
    img = cv2.imread(image_path)

    # Resize image
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

    # Normalize image
    img = img / 255.0

    # Reshape image
    img = np.reshape(img, (1, IMG_SIZE, IMG_SIZE, 3))

    # Predict
    prediction = model.predict(img)

    # Get class index
    class_index = np.argmax(prediction)

    # Get disease name
    disease_name = class_names[class_index]

    return disease_name