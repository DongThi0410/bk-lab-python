import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Input
from tensorflow.keras.optimizers import Adam;

DATA_DIR = "dataset"
CATEGORIES = ["yes", "no"]
IMG_SIZE = 100

data = []
for cate in CATEGORIES:
    path = os.path.join(DATA_DIR, cate)
    label = CATEGORIES.index(cate)
    for img in os.listdir(path):
        try:
            img_path = os.path.join(path, img)
            image = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
            data.append([image, label])
        except:
            pass
import random
random.shuffle(data)

X, y = [], []
for features, label in data:
    X.append(features)
    y.append(label)
    
X = np.array(X).reshape(-1, IMG_SIZE, IMG_SIZE, 1) /255.0
y = np.array(y)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = Sequential([
    Input(shape=(IMG_SIZE, IMG_SIZE, 1)),
    Conv2D(32, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Conv2D(2, (3,3), activation='relu'),
    Flatten(),
    Dense(128, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer=Adam(), loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs = 5, validation_data=(X_test, y_test))

loss, acc = model.evaluate(X_test, y_test)
print(f" Độ chính xác: {acc * 100:.2f}%")

model.save("brain_tumor_model.h5")

def predict_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Không đọc được ảnh từ đường dẫn: {image_path}")
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img.reshape(1, IMG_SIZE, IMG_SIZE, 1)/255.0
    prediction = model.predict(img)[0][0]
    label = "có u " if prediction > 0.5 else "khong co u"
    print(f"dự đoán: {label} (tỷ lệ: {prediction:.2f})")
    
    img_rgb = cv2.cvtColor(cv2.imread(image_path), cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.title(label)
    plt.axis("off")
    plt.show()
    
    