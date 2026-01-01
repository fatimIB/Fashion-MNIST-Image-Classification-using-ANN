# Projet : Classification d’Images de Vêtements avec un Réseau de Neurones Artificiels (ANN)

Ce projet a pour objectif de développer une application capable d’identifier automatiquement le type de vêtement à partir d’une image, en s’appuyant sur un modèle de réseau de neurones entraîné avec le dataset **Fashion MNIST**.

---

## Contenu de l’archive `Projet ANN.zip`

- `Présentation.pptx` : Slides de présentation du projet.
- `ScreenRecord App.mp4` : Vidéo de démonstration de l’application.
- `Classification d'Images Fashion MNIST avec Réseaux de Neurones Artificiels (ANN).pdf` : Rapport écrit du projet(Rremoved).
- `MNIST_Fashion.ipynb` : Code complet d’entraînement du modèle (exécuté dans Google Colab).
- `MNIST fashion/` : Dossier contenant le code de l’application Streamlit :
  - `app.py` : Code principal de l’application.
  - `fashion_mnist_model.h5` : Modèle entraîné sauvegardé.
- `fashion/` : Images d’exemple à utiliser pour tester l’application.

---

## Remarque Importante

Le fichier `fashion_mnist_model.h5` actuellement dans le dossier `MNIST fashion/` est **le modèle fonctionnel et validé**.  
Après la finalisation du rapport, une réexécution du notebook dans Google Colab a généré un autre modèle, mais les résultats étaient moins bons.  
Merci de **ne pas remplacer ce modèle**, afin de garantir le bon fonctionnement de l'application Streamlit.

---

## Technologies et dépendances nécessaires

- **Python**
- [Anaconda](https://www.anaconda.com/) (optionnel mais pratique)
- [Streamlit](https://streamlit.io/)
- [TensorFlow](https://www.tensorflow.org/)
- [NumPy](https://numpy.org/)
- [Matplotlib](https://matplotlib.org/)

### Installation rapide des bibliothèques :

```bash
pip install streamlit tensorflow numpy matplotlib
```

---

## Lancer l’application Streamlit

1. Ouvrir un terminal ou Anaconda Prompt.
2. Naviguer vers le dossier contenant `app.py` :

```bash
cd chemin/vers/MNIST fashion
```

3. Lancer l’application avec la commande suivante :

```bash
streamlit run app.py
```

4. Une interface web s’ouvrira automatiquement dans votre navigateur.  
   Vous pourrez y glisser/déposer une image pour obtenir la prédiction du modèle.

---

## Résumé

Ce projet illustre :

- l'utilisation d’un **réseau de neurones artificiels (ANN)**,
- l'entraînement sur un dataset d’images réalistes (**Fashion MNIST**),
- la création d’une **interface utilisateur interactive avec Streamlit**.

---

Merci pour votre attention
