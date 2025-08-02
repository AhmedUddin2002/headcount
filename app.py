import streamlit as st
import face_recognition
import numpy as np
from PIL import Image
import cv2

st.title("📸 Student Headcount from Classroom Photo")

uploaded_file = st.file_uploader("Upload a classroom photo", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Classroom Photo", use_column_width=True)

    # Convert image to numpy array
    image_np = np.array(image)

    # Detect faces
    face_locations = face_recognition.face_locations(image_np)
    count = len(face_locations)

    # Draw boxes
    for top, right, bottom, left in face_locations:
        cv2.rectangle(image_np, (left, top), (right, bottom), (0, 255, 0), 2)

    st.image(image_np, caption=f"Detected {count} Students", use_column_width=True)
    st.success(f"🎯 Total Students Detected: {count}")
