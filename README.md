<<<<<<< HEAD
# Brain Tumor MRI Classification using TensorFlow & EfficientNetB0

## Overview

This project is a deep learning-based web application that classifies brain MRI images into four categories:

- Glioma
- Meningioma
- Pituitary Tumor
- No Tumor

The model is built using TensorFlow/Keras with Transfer Learning (EfficientNetB0) and deployed as a Streamlit web application.

---

## Features

- Brain MRI image classification
- Transfer Learning using EfficientNetB0
- Data Augmentation
- Early Stopping
- Model Checkpoint
- Learning Rate Scheduler
- Confusion Matrix
- Classification Report
- Streamlit Web Application
- Easy-to-use interface

---

## Dataset

Dataset Source:
Brain Tumor MRI Dataset (Kaggle)

### Classes

- Glioma
- Meningioma
- Pituitary
- No Tumor

### Dataset Split

| Dataset | Images |
|----------|-------:|
| Training | 5600 |
| Testing | 1600 |

---

## Model Architecture

- EfficientNetB0 (ImageNet Pre-trained)
- GlobalAveragePooling2D
- Dropout (0.3)
- Dense (Softmax)

---

## Technologies Used

- Python
- TensorFlow
- Keras
- Streamlit
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Pillow

---

## Model Performance

- Test Accuracy: **80%**

> *Performance may improve further with additional fine-tuning, hyperparameter optimization, or more training data.*

---

## Project Structure

```text
Brain-Tumor-MRI-Classification/
│
├── app.py
├── Brain_Tumour_MRI.ipynb
├── brain_tumor_model.keras
├── requirements.txt
├── README.md/
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Brain-Tumor-MRI-Classification.git
```

Move into the project folder:

```bash
cd Brain-Tumor-MRI-Classification
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## How to Use

1. Launch the Streamlit application.
2. Upload a brain MRI image (.jpg).
3. The model predicts one of the four classes.
4. The prediction confidence score is displayed.

---

## Future Improvements

- Improve model accuracy through fine-tuning.
- Use larger and more diverse MRI datasets.
- Deploy on cloud platforms.
- Add Grad-CAM visualization for model interpretability.
- Support batch image prediction.

---

## Author

**Mohsin Iqubal**

MCA, Tezpur University

GitHub: https://github.com/mohsiniqubal

LinkedIn: https://www.linkedin.com/in/mohsin-iqubal-805145129/

Email: mohsiniqubal8@gmail.com

---

## License

This project is intended for educational and research purposes only. It should not be used as a substitute for professional medical diagnosis.
=======
# Brain-Tumor-MRI-Classification
This project is a deep learning-based web application that classifies brain MRI images into four categories:  - Glioma - Meningioma - Pituitary Tumor - No Tumor  The model is built using TensorFlow/Keras with Transfer Learning (EfficientNetB0) and deployed as a Streamlit web application
>>>>>>> 50175062fccb6d95b500c5e403f4fff5add678d9
