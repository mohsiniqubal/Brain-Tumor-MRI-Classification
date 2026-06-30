import streamlit as st
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

model = tf.keras.models.load_model("brain_tumor_model.keras")

classes = [
    "glioma",
    "meningioma",
    "notumor",
    "pituitary"
]

st.set_page_config(page_title="Brain Tumor MRI",layout="centered")

st.title("Brain Tumor MRI Classification")

uploaded = st.file_uploader(
    "Upload MRI Image",
    type=["jpg","jpeg","png"]
)

if uploaded:

    img=image.load_img(uploaded,target_size=(224,224))

    st.image(img,width=350)

    img=image.img_to_array(img)

    img=np.expand_dims(img,axis=0)

    prediction=model.predict(img)

    predicted=classes[np.argmax(prediction)]

    confidence=np.max(prediction)*100

    st.success(f"Prediction : {predicted}")

    st.write(f"Confidence : {confidence:.2f}%")