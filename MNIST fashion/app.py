import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import io

# Charger le modèle entraîné
model = tf.keras.models.load_model('fashion_mnist_model.h5')

# Définir les noms des classes (0 à 9)
class_names = ['T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat',
               'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle boot']

# Fonction pour préparer l’image avant la prédiction
def preprocess_image(image):
    
    # Convertir en niveaux de grise
    image = image.convert("L")
    
    # Vérifier si l'image est claire, si oui, inverser les couleurs
    img_array = np.array(image)
    if np.mean(img_array) > 127:
        img_array = 255 - img_array  # Inverser les couleurs (fond noir, forme claire)
    
    # Redimensionner l’image à 28x28 tout en gardant le ratio
    image = Image.fromarray(img_array)
    image.thumbnail((28, 28), Image.LANCZOS)
    
    # Créer une nouvelle image 28x28 avec fond noir
    new_img = Image.new('L', (28, 28))
    new_img.paste(image, ((28 - image.size[0]) // 2, (28 - image.size[1]) // 2))
    
    # Normaliser les valeurs de pixels entre 0 et 1
    final_array = np.array(new_img) / 255.0
    
    # Ajouter les dimensions nécessaires : (1, 28, 28, 1)
    final_array = np.expand_dims(final_array, axis=-1) # Ajouter canal
    final_array = np.expand_dims(final_array, axis=0)  # Ajouter batch
    
    return final_array


# Streamlit UI
st.title("Fashion MNIST Image Classification")
st.write("Upload an image of a clothing item to predict its category.")

# Image uploader
uploaded_image = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])

if uploaded_image is not None:
   # Ouvrir l’image
    image = Image.open(uploaded_image)

    # Afficher l’image téléchargée
    st.image(image, caption='Uploaded image',width=200)

    # Prétraiter l’image pour la rendre compatible avec le modèle
    processed_image = preprocess_image(image)

    # Faire la prédiction avec le modèle
    predictions = model.predict(processed_image)
    predicted_label = np.argmax(predictions)  # Prendre l’indice avec la plus grande probabilité
    predicted_class = class_names[predicted_label]  # Obtenir le nom de la classe

    # Afficher la classe prédite
    st.write(f"Prediction : **{predicted_class}**")