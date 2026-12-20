
# ✍️ Handwritten Digit Recognition Using KNN

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python">
  <img src="https://img.shields.io/badge/Algorithm-KNN-orange">
  <img src="https://img.shields.io/badge/Library-Scikit--learn-F7931E">
  <img src="https://img.shields.io/badge/Project-Completed-success">
</p>

## 📌 Project Overview

This project is a Machine Learning-based Handwritten Digit Recognition System using the K-Nearest Neighbors (KNN) algorithm.

It uses the built-in Digits Dataset from Scikit-learn to recognize handwritten numbers from 0 to 9.

The model learns patterns from handwritten digit images and predicts the correct digit.

## 🎯 Objectives

- Understand handwritten image recognition.
- Learn how computers interpret pixel values.
- Implement the KNN classification algorithm.
- Train and test a machine learning model.
- Evaluate model accuracy.
- Predict handwritten digits.

## 🛠️ Technologies Used

- Python
- Scikit-learn
- NumPy
- Machine Learning
- K-Nearest Neighbors (KNN)

## 📂 Project Structure

```text
Handwritten-Digit-Recognition/
│
├── digit_recognition.py
├── requirements.txt
└── README.md
```

## ⚙️ How It Works

1. Load the Digits Dataset using Scikit-learn.
2. Extract image features and target labels.
3. Split the dataset into 80% training and 20% testing data.
4. Create a KNN classification model.
5. Train the model using training data.
6. Calculate model accuracy using testing data.
7. Predict the first 10 handwritten digits.
8. Compare predicted values with actual labels.

## 🧠 Algorithm Used: KNN

K-Nearest Neighbors is a supervised machine learning algorithm.

It classifies new data by finding the nearest data points and selecting the most common class among them.

In this project, KNN recognizes handwritten digits between 0 and 9.

## 📊 Dataset Information

Dataset: Scikit-learn Digits Dataset

- Total Classes: 10 (0–9)
- Image Size: 8 × 8 pixels
- Features: 64
- Target: Handwritten digit labels

## 🚀 Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Handwritten-Digit-Recognition.git
```

### 2. Open Project Folder

```bash
cd Handwritten-Digit-Recognition
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Python File

```bash
python digit_recognition.py
```

## 📈 Model Evaluation

The model performance is measured using accuracy.

```python
acc = model.score(X_test, Y_test)
print("Accuracy:", acc * 100, "%")
```

The actual accuracy is displayed when the program runs.

## 📚 What I Learned

- Basics of Machine Learning.
- Supervised Learning and Classification.
- Working with Scikit-learn datasets.
- Training and testing ML models.
- Understanding the KNN algorithm.
- Evaluating model accuracy.
- Working with image pixel data.

## 🔮 Future Improvements

- Add a graphical user interface (GUI).
- Allow users to upload handwritten images.
- Experiment with different K values.
- Compare KNN with other ML algorithms.
- Improve prediction performance.

## 👨‍💻 Author

**Hooria Ahmad**

Python & Machine Learning Enthusiast

GitHub: https://github.com/hooriaahmad213-dotcom

---

⭐ If you like this project, don't forget to give it a star!

**Thank you for visiting my repository! 🚀**
