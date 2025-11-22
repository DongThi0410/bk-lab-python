import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
import numpy as np
from tensorflow.keras.models import Model
import tensorflow as tf
import matplotlib.pyplot as plt


model = Model("brain_tumor_model.h5")
IMG_SIZE = 100
def get_gradcam_heatmap(img_array, model, last_conv_layer_name):
    grad_model = Model(
        inputs = [model.inputs],
        outputs=[model.get_layer(last_conv_layer_name).output, model.output]
    )
    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = predictions[:, 0]
    grads = tape.gradient(loss, conv_outputs)
    
    pooled_grads  = tf.reduce_mean(grads, axis=(0, 1, 2))
    conv_outputs = conv_outputs[0]
    
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)
    heatmap = np.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
    return heatmap.numpy()
    

root = tk.Tk()
root.title("AI detected u brain from image MRI")
root.geometry("400x500")

image_label = tk.Label(root)
image_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 16), fg = "blue")
result_label.pack(pady=20)

def select_image():
    path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png *.jpeg")])
    if path:
        img = Image.open(path)
        img = img.resize((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        image_label.config(image=img_tk)
        image_label.image = img_tk
        
        result, score = predict_image(path)
        result_label.config(text=f"{result}\n(Xac suat: {score: .2f})")
    
def predict_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Không đọc được ảnh từ đường dẫn: {image_path}")
    img_resized = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img_array = img_resized.reshape(1, IMG_SIZE, IMG_SIZE, 1)/255.0
    prediction = model.predict(img)[0][0]
    label = "có u " if prediction > 0.5 else "khong co u"
    print(f"dự đoán: {label} (tỷ lệ: {prediction:.2f})")
    
    heatmap = get_gradcam_heatmap(img_array, model)
    img_rgb = cv2.cvtColor(cv2.imread(image_path), cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.title(label)
    plt.axis("off")
    plt.show()
    
    
btn = tk.Button(root, text = "select img MRI", command=select_image, font=("Arial", 14))
btn.pack(pady=10)
root.mainloop()