# Laboratory 2 - Model Optimization and Export for Embedded Deployment

In this laboratory, we continue the heart-sound classification exercise from Laboratory 1. You are going to train and compare convolutional neural networks on a computer using TensorFlow and Keras, import two float32 candidates into SCADE Onemodels, generate C code, and run the compiled models on a Raspberry Pi 3 Model B with 1 GB RAM. Python loads a WAV recording from the microSD card, reproduces the training preprocessing, and calls the generated C through a a Python wrapper.

The engineering objective is to classify a recording from the testing dataset within 60 seconds of starting the application. Meeting this objective requires measurements on the actual Raspberry Pi. Parameter counts and operation counts guide the design but do not establish execution time or peak memory use.

Training, hyperparameter search, pruning and quantization experiments, Scade One import, code generation, and the generation of the Python Wrapper on Windows take place on the computer. Compile the generated C on the Raspberry Pi for its Linux ARM64 environment. If measurements miss the deployment target, return to the computer to revise the candidate, then repeat export, numerical comparison, and target measurements.

Complete Laboratory 1 first, particularly its data preparation and Sections 28 to 30 on the importer, code generation, and Python wrapper.

> **⚠️ Your work goes in your own repository.** In this laboratory you use Git to move files from the computer to the Raspberry Pi. Do it in **your own fork** of the course repository (section 4), never in the course repository itself (`alexp25/scade-labs`): it is read-only course material. Every branch, commit and push in this laboratory happens in your fork.

## 1. Learning outcomes and practical scope

By the end of the laboratory, you should be able to distinguish parameter storage, activation memory, and total application memory; compare CNNs using validation performance and deployment cost; run a small hyperparameter search and an unstructured pruning experiment; explain structured channel pruning; examine a Keras quantization experiment and some of the limitations of the currently available SCADE One importer; export complete Keras models; compare Keras and generated C scores; compile C for Linux ARM64; and measure the complete audio-to-prediction pipeline.

The final application uses a hardcoded path to a WAV file. You will copy the audio files manually.

This is an educational integration prototype. Generated C does not establish clinical validity, qualify the beta importer, or certify a medical device. A murmur also does not by itself establish a diagnosis. The labels used here describe audible murmur presence. A sigmoid score is not automatically a calibrated clinical probability.

## 2. Software Design Choices

Write the WAV loading, signal filtering, spectrogram rendering, input preparation, and application control in Python. Scade One generates the neural network implementation in C from the model trained on the computer. This division reuses Laboratory 1 and makes each processing stage measurable. A later extension can move preprocessing and integration into C, provided the numerical behavior is checked again.

Develop and inspect the training experiments in a Jupyter notebook. For the Raspberry Pi, use separate modules described in the subsequent sections. Keep TensorFlow, Keras, and the Scade One API out of the Pi runtime.

## 4. Set up the computer before the session

Training can run on a supported Windows, macOS, or Linux installation with compatible TensorFlow packages. This laboratory uses Windows for SCADE One, the supplied importer, and Python Wrapper generation. Check the installed product and importer versions rather than assuming that a training environment is also an importer environment.

In case you skipped the first lab, follow the instructions within it for setting up Jupyter Notebook, for installing SCADE One and for converting a Keras model into a SCADE One model using the dedicated module.

Fork the course repository to your own GitHub account: open <https://github.com/alexp25/scade-labs>, click **Fork**, and keep the name `scade-labs`. Then clone **your fork** locally:

`git clone https://github.com/<your-username>/scade-labs.git`

If you don’t have the git utility installed, follow the instructions on <https://git-scm.com/install/> to install it.

Check the current branch with git status. Create a new branch in your fork using the command : git checkout -b \<branch name\> . The new branch will be particularly useful later because you will have to move from the computer to the Raspberry Pi the python wrappers for running the C code equivalent to the Keras models. Another alternative would be to use a USB stick for moving the files, but using your fork is more convenient. Never push to the course repository (`alexp25/scade-labs`): your work belongs in your fork.

![](Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/image1.png)

Activate the environment from Laboratory 1, or create a new one with python -m venv .venv. On Windows activate it with .venv\Scripts\activate; on macOS/Linux use “. .venv/bin/activate”. Use the following commands for installing the libraries used throughout this lab. Some of them were already used in lab1. If the libraries are already installed, pip will skip installing them.

Upgrade pip:

``` text
python -m pip install --upgrade pip
```

Install the packages required throughout the laboratory:

``` text
pip install tensorflow keras numpy scipy matplotlib pandas scikit-learn librosa soundfile jupyter ansys-scadeone-core keras-tuner tensorboard
```

Create a new jupyter notebook for laboratory 2 and choose the virtual environment you installed the libraries on as the kernel of the jupyter notebook.

## 5 Set up a new Raspberry Pi 3 Model B

Prepare a Raspberry Pi 3 Model B, a suitable 5 V micro USB supply, a microSD card of at least 32 GB, a card reader (not necessary if the computer you use already has an SD card slot), a full size HDMI cable and monitor, and a USB keyboard and mouse. A 5 V 2.5 A supply is the usual reference for the Pi 3. The board has a quad core 1.2 GHz processor and 1 GB RAM.

### Install the operating system

1\. On the laptop, install Raspberry Pi Imager from the official Raspberry Pi website: <https://www.raspberrypi.com/software/> .

2\. Insert the microSD card into the card reader. Open the Raspberry Pi Imager. Select Raspberry Pi 3 as the device from the list shown when the Imager opens.

![](Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/image2.png)

3\. Then, select the 64bit Raspberry Pi OS (Standard version. Neither the Lite version, nor the Full version).

![](Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/image3.png)

4\. Select the correct microSD card as the destination. Writing the image erases that card, so verify the device before proceeding.

5\. Configure a username, password, keyboard layout, locale, timezone, and Wi Fi country. The username used in commands is your chosen username; there is no assumption of a default pi account. Configure a 2.4 GHz network if using the Pi 3B Wi Fi interface.

6\. Write and verify the image. Safely eject the card, insert it in the powered off Raspberry Pi, and connect the monitor, keyboard, and mouse. Connect power last.

7\. Complete the first boot prompts. Connect to the network and open Terminal. The same microSD card holds the operating system and the audio directory used in this laboratory.

The 64 bit OS is an intentional choice. It matches the 64 bit ARM build and avoids assuming that proxy offset and pointer conventions generated for a 64 bit host will work on a 32 bit user space. This is a Linux computer deployment, not a bare metal microcontroller deployment.

### Install the necessary dependencies on Raspberry Pi

``` text
sudo apt update
sudo apt full-upgrade -y
sudo apt install -y git build-essential binutils file time python3
```

An editor is optional; use the installed text editor or an editor available for your OS and architecture. If you would like to use Visual Studio code you can install it by running :

``` text
sudo apt install -y code
```

Reboot the system then by running : sudo reboot

Choose a working directory where you can clone your fork of the course repository. It might come in handy later. You could call the directory “GitHub Projects” or something similar and you could place it it /home/\<user name\>/.

Open the terminal and change the current directory to the previously created directory.

`git clone https://github.com/<your-username>/scade-labs.git`

Change the current branch to the previously created one.

git checkout \<previously created branch name\>

## 6. Dataset

We are going to use the same publicly available datasets as in lab1 : PhysioNet/Computing in Cardiology Challenge 2016 dataset and George B. Moody PhysioNet Challenge 2022 dataset. We are merging these two datasets, removing the heart sounds recordings labeled as “Unknown” beforehand for obtaining a more comprehensive dataset.

We are assuming that you already solved lab 1. In this case, you should already have the relevant original and filtered recordings split into classes and the spectrograms generated and split into classes as well. Otherwise, you can follow the steps from lab 1 to download the datasets, merge them, split them into the class containing healthy heart sounds recordings and the class of heart sounds recordings containing murmurs, filter the recordings and generate the spectrograms starting from the filtered recordings.

## 7. Building multiple predefined models

Within this exercise we are going to build 9 different CNNs. We will choose later the most suitable one for using it on the Raspberry Pi.

There are multiple aspects which can alter the performance of a model. Obviously, modifying the architecture can lead to different predictions. We are going to use 3 slightly different architectures for this exercise, each one using another learning rate. If the learning rate is high, it can speed up the training process and make the model converge quicker, but it may not find the global minimum and cause the loss function to bounce around the same values, failing to converge. A low learning rate takes more computational power and time to train the model, it may lead to the global minimum, but it may also get trapped in local minima or saddle points which may cause the model not to learn enough.\
\
All of the architectures use couple of convolutional layers interlaced with max pooling layers, a flatten layer, a dense layer with multiple artificial neurons, a dropout layer and the final dense layer with only one artificial neuron, suitable for binary classification.

The first architecture uses only 2 convolutional and max pooling layers, 16 units for the first dense layer, a dropout rate of 20% and a 10<sup>-3</sup> learning rate. The second one uses 3 convolutional and max pooling layers, 32 units for the first dense layer, a 30% dropout rate and a 5\*10<sup>-4</sup> learning rate. The last one uses 4 convolutional and max pooling layers, 32 units for the first dense layer, a 40% dropout rate and a 3\*10<sup>-4</sup> learning rate.

Another self-explanatory aspect is the data the model uses for training. We don’t have other data sources, but we will split the dataset we already have in 3 different ways. Use the following training, validation, and test proportions :

1\. 70% training data, 10% validation data, 20% testing data;

2\. 85% training data, 5% validation data, 10% testing data,

3\. 90% training data, 5% validation data, 5% testing data.

We will also choose 3 different seeds, one for each dataset split, for shuffling the dataset.

All of the models will receive as inputs 64x64 pixels grayscale normalized spectrograms and they will be trained for 15 epochs. The initially generated spectrograms are RGB and are sized at 600x400 px, so they will be adjusted. These modifications are done for decreasing the necessary computational power.

Before starting to create the models you have to create the folders where the data will reside.

The folder structure we are going to use is the following :

- 70_10_20

  - testing

    - Normal

    - Murmur

  - training

    - Normal

    - Murmur

  - validation

    - Normal

    - Murmur

- 85_5_10

  - testing

    - Normal

    - Murmur

  - training

    - Normal

    - Murmur

  - validation

    - Normal

    - Murmur

- 90_5_5

  - testing

    - Normal

    - Murmur

  - training

    - Normal

    - Murmur

  - validation

    - Normal

    - Murmur

You can create the folders for every dataset split wherever you want, but they fit well inside the folder which already contains the original merged dataset you created in lab1.

Copy the whole dataset in the “training” folders created for every split : 70_10_20/training, 85_5_10/training and 95_5_5/training. The code you are going to implement will move the required amount of images from there to the validation and testing folders.

Import the necessary libraries :

``` text
import os
os.environ["KERAS_BACKEND"] = "tensorflow"
import keras
from keras import layers
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import shutil
import random
import sys
import ctypes
import threading
from sklearn.metrics import (
    accuracy_score, confusion_matrix, classification_report,
    ConfusionMatrixDisplay,
)
from sklearn.model_selection import train_test_split
from pathlib import Path
import seaborn as sns
import librosa
import scipy.signal as signalpy
from scipy.io import wavfile
from ansys.scadeone.core import ScadeOne
from ansys.scadeone.core.svc.pywrapper.python_wrapper import PythonWrapper
from sklearn.metrics import classification_report, confusion_matrix
```

Check the versions of the Keras and Tensorflow libraries along with the devices you can run machine learning related computations on :

``` text
print("Keras version:", keras.__version__)
print("TensorFlow version:", tf.__version__)
print(tf.config.list_physical_devices())
```

Assign the paths to the folders where training, validation and testing datasets for each split will reside. Create the necessary variables which will be used further.

``` text
# Replace these paths with your own.
train_70 = Path(r"<path to 70_10_20\training>")
val_70   = Path(r"<path to 70_10_20\validation>")
test_70  = Path(r"<path to 70_10_20\testing>")

train_85 = Path(r"<path to 85_5_10\training>")
val_85   = Path(r"<path to 85_5_10\validation>")
test_85  = Path(r"<path to 85_5_10\testing>")

train_90 = Path(r"<path to 90_5_5\training>")
val_90   = Path(r"<path to 90_5_5\validation>")
test_90  = Path(r"<path to 90_5_5\testing>")

# Name, training folder, validation folder, testing folder,
# validation fraction, testing fraction, split seed.
splits = [
    ("70_10_20", train_70, val_70, test_70, 0.10, 0.20, 42),
    ("85_5_10", train_85, val_85, test_85, 0.05, 0.10, 43),
    ("90_5_5", train_90, val_90, test_90, 0.05, 0.05, 44),
]

MOVE_IMAGES = True  # Set to False after the files have been split.

CLASS_NAMES = ["Normal", "Murmur"]  # Normal = 0, Murmur = 1
IMAGE_SIZE = (64, 64)
BATCH_SIZE = 32
EPOCHS = 15
TRAIN_SEED = 123
```

Let’s move now the images from the training folder to the validation and testing folders :

``` text
if MOVE_IMAGES:
    for name, train_dir, val_dir, test_dir, val_fraction, test_fraction, seed in splits:
        # Prevent a second run from moving more images into existing splits.
        if any(val_dir.rglob("*.png")) or any(test_dir.rglob("*.png")):
            raise ValueError(f"{name}: validation/testing already contain PNGs. "
                             "Set MOVE_IMAGES = False if splitting is complete.")

    for name, train_dir, val_dir, test_dir, val_fraction, test_fraction, seed in splits:
        print(f"\nSplit {name} (seed {seed})")
        rng = random.Random(seed)

        for class_name in CLASS_NAMES:
            images = sorted((train_dir / class_name).glob("*.png"))
            rng.shuffle(images)

            n_val = int(len(images) * val_fraction)
            n_test = int(len(images) * test_fraction)

            for image in images[:n_val]:
                shutil.move(image, val_dir / class_name / image.name)

            for image in images[n_val:n_val + n_test]:
                shutil.move(image, test_dir / class_name / image.name)

            print(f"{class_name}: {len(images) - n_val - n_test} training, "
                  f"{n_val} validation, {n_test} testing")
```

Define the configurations of the models, the load_images() function which processes the spectrogram images and creates a tf.data.Dataset object and the build_model() function which actually creates the architecture of the model.

``` text
configs = [
    {"name": "cnn_2_blocks", "filters": [4, 8],
     "dense_units": 16, "dropout": 0.20, "learning_rate": 0.001},
    {"name": "cnn_3_blocks", "filters": [8, 16, 24],
     "dense_units": 32, "dropout": 0.30, "learning_rate": 0.0005},
    {"name": "cnn_4_blocks", "filters": [8, 16, 24, 32],
     "dense_units": 32, "dropout": 0.40, "learning_rate": 0.0003},
]

def load_images(folder, shuffle):
    dataset = tf.keras.utils.image_dataset_from_directory(
        str(folder),
        labels="inferred",
        label_mode="binary",
        class_names=CLASS_NAMES,
        color_mode="grayscale",
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        shuffle=shuffle,
        seed=TRAIN_SEED,
    )
    return dataset.map(lambda images, labels: (images / 255.0, labels))

def build_model(config):
    layers = tf.keras.layers
    model = tf.keras.Sequential(name=config["name"])
    model.add(tf.keras.Input(shape=(*IMAGE_SIZE, 1)))

    for filters in config["filters"]:
        model.add(layers.Conv2D(filters, 3, activation="relu"))
        model.add(layers.MaxPooling2D(pool_size=2))

    model.add(layers.Flatten())
    model.add(layers.Dense(config["dense_units"], activation="relu"))
    model.add(layers.Dropout(config["dropout"]))
    model.add(layers.Dense(1, activation="sigmoid"))

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=config["learning_rate"]),
        loss="binary_crossentropy",
        metrics=["accuracy", tf.keras.metrics.Precision(name="precision"),
                 tf.keras.metrics.Recall(name="recall")],
    )
    return model

def plot_training_history(history, model_name):
    epochs = range(1, len(history.history['accuracy']) + 1)
    # Plot Accuracy
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    plt.plot(epochs, history.history['accuracy'], 'b', label='Training Accuracy')
    plt.plot(epochs, history.history['val_accuracy'], 'r', label='Validation Accuracy')
    plt.title('Training and Validation Accuracy')
    plt.xlabel('Epochs')
    plt.ylabel('Accuracy')
    plt.legend()
    # Plot Recall
    plt.subplot(1, 2, 2)
    plt.plot(epochs, history.history['recall'], 'b', label='Training Recall')
    plt.plot(epochs, history.history['val_recall'], 'r', label='Validation Recall')
    plt.title('Training and Validation Recall')
    plt.xlabel('Epochs')
    plt.ylabel('Recall')
    plt.legend()
    plt.show()
    plt.savefig(f"{model_name}_accuracy_loss_curves.png")
```

Train the nine models, save them in .keras files, save a .txt file for each model which contains details about the model and save a plot of the training and validation accuracy and loss. Training all nine models took 7 minutes on an Apple MacBook Pro with Apple Silicon M4 and 16GB RAM.

``` text
print("Saving models in:", Path.cwd())

for name, train_dir, val_dir, test_dir, val_fraction, test_fraction, seed in splits:
    training_dataset = load_images(train_dir, shuffle=True)
    validation_dataset = load_images(val_dir, shuffle=False)

    for config in configs:
        filename = f"{name}_{config['name']}"
        print(f"\nTraining {filename}")
        tf.keras.backend.clear_session()
        tf.keras.utils.set_random_seed(TRAIN_SEED)

        model = build_model(config)
        history = model.fit(
            training_dataset,
            validation_data=validation_dataset,
            epochs=EPOCHS,
        )
        model.save(filename + ".keras")
	plot_training_history(history, filename)

        with open(filename + ".txt", "w", encoding="utf-8") as report:
            report.write(f"Model file: {filename}.keras\n")
            report.write(f"Train/validation/test (%): {name.replace('_', '/')}\n")
            report.write(f"Split seed: {seed}; training seed: {TRAIN_SEED}\n")
            report.write(f"Classes: {CLASS_NAMES} (indices 0, 1)\n")
            report.write(f"Input: {IMAGE_SIZE}, grayscale, pixels divided by 255\n")
            report.write(f"Epochs: {EPOCHS}; batch size: {BATCH_SIZE}\n")
            report.write("Optimizer: Adam; loss: binary_crossentropy\n")
            report.write(f"CNN configuration: {config}\n")
            report.write("Blocks: Conv2D (3x3, valid, ReLU) + MaxPooling2D (2x2)\n")
            report.write("Head: Flatten, Dense (ReLU), Dropout, Dense (sigmoid)\n")
            report.write("\nArchitecture summary:\n")
            model.summary(print_fn=lambda line: report.write(line + "\n"))
            report.write("\nValidation at the last epoch (threshold 0.5):\n")
            for metric, values in history.history.items():
                if metric.startswith("val_"):
                    report.write(f"{metric}: {values[-1]:.4f}\n")
```

Proposed exercise :

1\. Inspect the plots illustrating the evolution of the loss and accuracy throughout the epochs. Do the models show signs of under or overfitting?

2\. Do the models with more convolutional layers have more parameters? Explain.

Let’s evaluate the models on the testing datasets now. For each model we are going to create a text file named \<model name\>\_test_predictions.txt containing the raw sigmoid predictions of the model and the true label which should have been predicted. Also, we will generate the confusion matrix and classification report for each model and append them to the \<mode name\>.txt created previously during the training. We are going to use for now a 0.5 split threshold.

``` text
model_name = "<model name>" #e.g. : 70_10_20_cnn_2_blocks
test_dir = <variable containing the testing dataset of the split you want to use> # e.g. : test_70
threshold = 0.5

model = tf.keras.models.load_model(f"{model_name}.keras", compile=False)
testing_dataset = load_images(test_dir, shuffle=False)

# Collect each score and its true label from the same batch.
y_true = []
scores = []

for images, labels in testing_dataset: #loops over the batches of images and labels in the testing dataset
    # Using def call(self, inputs, training=False) of the model instance returns the raw sigmoid scores. The training argument is set to False to avoid applying dropout during inference.
    batch_scores = model(images, training=False).numpy().ravel() 
    # .extend() is appropriate instead of .append() because .extend() adds each element of the iterable to the list, while .append() would add the entire iterable as a single element. Here, we want to add each score individually to the scores list.
    scores.extend(batch_scores)
    y_true.extend(labels.numpy().ravel().astype(int))

# Save the raw sigmoid scores before applying the threshold.
predictions_file = f"{model_name}_test_predictions.txt"
with open(predictions_file, "w", encoding="utf-8") as file:
    file.write("Image index\tTrue class\tMurmur score\n")
    for index, (label, score) in enumerate(zip(y_true, scores), start=1):
        file.write(f"{index}\t{CLASS_NAMES[label]}\t{score:.9g}\n")

# Normal = 0; Murmur = 1.
y_pred = (np.array(scores) >= threshold).astype(int)

report = classification_report(
    y_true, y_pred, labels=[0, 1], target_names=CLASS_NAMES, zero_division=0
)
matrix = confusion_matrix(y_true, y_pred, labels=[0, 1])

results = (
    f"Test evaluation — threshold: {threshold}\n\n"
    f"Classification report:\n{report}\n"
    f"Confusion matrix (rows: true, columns: predicted; order: Normal, Murmur):\n"
    f"{matrix}\n"
)

# Append to the report created during training.
with open(f"{model_name}.txt", "a", encoding="utf-8") as file:
    file.write("\n" + results)

print(results)
print(f"Raw scores saved in: {predictions_file}")
```

Proposed Exercises :

1\. Inspect the confusion matrices and the raw predictions and decide whether another split threshold would have better results. If you found an alternative, change the threshold and evaluate the model again.

2\. Is there any model who did not make any prediction as if the recording would contain murmurs? If so, this is a common trap for unbalanced datasets. An imbalanced dataset can produce high accuracy while Murmur recall is zero. Think about which could be the possible reasons why the model did not learn how to generalize.

## 8. Hyperparameters Tuning

Hyperparameter tuning is the process of comparing different settings to find a configuration that performs well on validation data.

**KerasTuner** automates this comparison for Keras models. You define which settings can vary (the *search space*), how to build a model from those settings, and which metric to use to rank the results (the *objective*). Each **trial** trains a model with one configuration and measures how well it performs on the validation set. Automated tuning is useful once you have a working baseline and want to compare alternatives systematically.

**Grid Search** tries every combination of the specified values. Grid Search is easy to interpret when there are only a few combinations, but it becomes expensive as the search space grows. In a larger search, Random Search can sample a subset of the configurations within a fixed training budget. In either case, you need to use the **validation set** to select the model and reserve the **test set** for the final evaluation.

For this exercise we are going to train three CNNs on the same 70/10/20 split we created in the previous exercise. Each CNN will have three convolution–pooling blocks. The first two blocks will have two convolutional layers each. We use KerasTuner to vary the number of convolutions in the **last block** from one to three. This produces models with **5, 6, and 7 convolutional layers**. We will keep the input size, filter counts, learning rate, dropout, and number of epochs fixed so that depth is the architectural choice being tested. This exercise fits well for using grid search because the total number of possible models is small.

We will rank the models by **validation PR-AUC (precision-recall area under the curve)**. This metric summarizes the trade-off between precision and recall for the Murmur (1) class across thresholds, rather than judging the model only when the threshold is 0.5.

PR-AUC is threshold-independent for ranking this validation set, but it is sensitive to class prevalence and depends on the metric implementation. tf.keras.metrics.AUC(curve="PR") uses a finite threshold approximation. Although thry are similar, do not assume PR-AUC equals scikit-learn average_precision_score. PR_AUC uses the trapezoidal rule, assuming linear interpolation between consecutive curve points. The average precision score weights precision values by the corresponding increases in recall, without linear interpolation. Consequently, identical predictions can produce different scores. Linear interpolation can sometimes give an overly optimistic estimate. Compare candidates on the same validation population.

``` text
import keras_tuner as kt

train_ds = load_images(train_70, shuffle=True)
val_ds = load_images(val_70, shuffle=False)

def build_tuner_model(hp):
    # This is the only hyperparameter in the search.
    last_block_convs = hp.Choice("last_block_convs", [1, 2, 3])

    layers = tf.keras.layers
    model = tf.keras.Sequential(name=f"70_10_20_KT_cnn_{4 + last_block_convs}_convs")
    model.add(tf.keras.Input(shape=(*IMAGE_SIZE, 1)))

    filters_per_block = [8, 16, 24]
    convs_per_block = [2, 2, last_block_convs]

    for filters, num_convs in zip(filters_per_block, convs_per_block):
        for _ in range(num_convs):
            model.add(layers.Conv2D(filters, 3, padding="valid", activation="relu"))
        model.add(layers.MaxPooling2D(pool_size=2))

    model.add(layers.Flatten())
    model.add(layers.Dense(32, activation="relu"))
    model.add(layers.Dropout(0.3))
    model.add(layers.Dense(1, activation="sigmoid"))

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss="binary_crossentropy",
        metrics=[
            tf.keras.metrics.AUC(curve="PR", name="pr_auc"),
            tf.keras.metrics.Precision(name="precision"),
            tf.keras.metrics.Recall(name="recall"),
        ],
    )
    return model

tuner = kt.GridSearch(
    build_tuner_model,
    objective=kt.Objective("val_pr_auc", direction="max"),
    max_trials=3,
    directory="keras_tuner_runs",
    project_name="cnn_depth_70_10_20",
    overwrite=True,
)
```

The tuner uses overwrite=True, which replaces an existing search with the same project name. Use a new project_name or preserve the previous results first. Set tf.keras.utils.set_random_seed(TRAIN_SEED) before each independent search; use repeated runs if you need to estimate training variability. get_best_models() restores the best objective checkpoint for each trial, not necessarily its last epoch.

``` text
tuner.search(train_ds, validation_data=val_ds, epochs=15)

# Load all three models, ranked by validation PR-AUC.
for rank, model in enumerate(tuner.get_best_models(num_models=3), start=1):
    metrics = model.evaluate(val_ds, return_dict=True, verbose=0)
    model.save(f"{model.name}.keras")
    
    with open(model.name + ".txt", "w", encoding="utf-8") as report:
        report.write(f"Model file: {model.name}.keras\n")
        report.write(f"Train/validation/test (%): 70/10/20\n")
        report.write(f"Classes: {CLASS_NAMES} (indices 0, 1)\n")
        report.write(f"Input: {IMAGE_SIZE}, grayscale, pixels divided by 255\n")
        report.write(f"Epochs: 15; batch size: {BATCH_SIZE}\n")
        report.write("Optimizer: Adam; loss: binary_crossentropy\n")
        report.write("\nArchitecture summary:\n")
        model.summary(print_fn=lambda line: report.write(line + "\n"))
        report.write("\nMetrics :\n")
        report.write(
            f"{rank}. {model.name} | parameters: {model.count_params():,} | "
            f"val PR-AUC: {metrics['pr_auc']:.3f} | "
            f"val precision: {metrics['precision']:.3f} | "
            f"val recall: {metrics['recall']:.3f}"
        )
```

Evaluate the three candidates on the same validation subset using Section 7, just by modifying model_name and test_dir accordingly.

Proposed exercises :

1\. Does the model with the best PR-AUC also have the best recall at 0.5? Why might the rankings differ?

2. Does adding convolutions always increase the parameter count here? Look at how padding="valid" changes the input size of Flatten and the following Dense layer.

3. Which model would you benchmark first on the Raspberry Pi, and why? What would you measure before making the final choice?

## 9. Transfer Learning

**Transfer learning** starts with a model whose weights were learned on a previous task. Instead of learning every feature from scratch, we reuse part of that model as a *feature extractor* and attach a new *classification head*. In this exercise, we freeze the pretrained layers and train only the new head to distinguish recordings classified as Normal from the ones classified as Murmur. This is useful when labeled examples are limited: the new classifier starts from an existing representation rather than having to learn one from the beginning.

From the candidate backbones considered for this exercise, we chose the **ResNet50 prefix** because its layer types are registered in the SCADE One importer used in this lab. **MobileNetV3Small** would be our first candidate for a lightweight CPU model if the necessary operators were available, but it relies on depthwise convolutions, which this importer does not implement. Also, the available ResNet50 in tensorflow used ImageNet, a huge dataset of photographs depicting different objects, for training it. Registered layer types are a starting point, not proof that the entire graph converts correctly. Before deployment, we need to compare the Keras and generated C outputs on identical inputs and measure the complete inference pipeline on the Raspberry Pi.

Although ImageNet contains photographs, early convolutional filters can respond to patterns such as edges, bands, and local changes in intensity. Similar patterns can occur in spectrograms along the time and frequency axes. The pretrained filters were not trained to recognize heart murmurs, but the new classification head can learn which of their responses are useful for that task. Whether this helps must be checked against a model trained from scratch on the same data.

**ResNet50** begins with a convolution and max pooling, followed by four stages of residual blocks. A typical block uses a 1 × 1 convolution, a 3 × 3 convolution, and another 1 × 1 convolution. A shortcut carries the block input, or a projected version of it, to an addition at the end of the block. This lets the convolutional branch learn a correction to the shortcut signal. Residual connections make deep networks easier to optimize and helped ResNet achieve strong image recognition results.

We retain only the **initial convolution and pooling layers and the first residual block**, ending at conv2_block1_out. The retained layers can still extract local patterns, while discarding the later blocks reduces the amount of computation needed on the Raspberry Pi. Freezing the retained layers prevents their weights from changing during training; **truncating** the network is what removes computation at inference time.

Use a classification head consisting of a 1 by 1 Conv2D layer, 4 by 4 max pooling, Flatten, a hidden Dense layer, and a one-unit sigmoid Dense layer. Grid search compares 8 or 16 convolution filters and 16 or 32 hidden Dense units, giving four combinations. The term units refers to the hidden Dense layer, not the first convolution. The pretrained filters are a hypothesis to test, not a guarantee of better spectrogram features.

``` text
def prepare_resnet_input(images, labels):
    # load_images() returns grayscale pixels in [0, 1].
    # tf.image.grayscale_to_rgb does not paint back the image. I just copies the grayscale channel in all 3 RGB channels.
    rgb = tf.image.grayscale_to_rgb(images * 255.0)
    images = tf.keras.applications.resnet.preprocess_input(rgb)
    return images, labels

train_ds = load_images(train_70, shuffle=True).map(prepare_resnet_input)
val_ds = load_images(val_70, shuffle=False).map(prepare_resnet_input)

def build_resnet_classifier(hp):
    resnet = tf.keras.applications.ResNet50(
        weights="imagenet",
        include_top=False,
        input_shape=(*IMAGE_SIZE, 3),
    )
    resnet.trainable = False

    # Connect the head directly to the retained graph, without a nested model.
    x = resnet.get_layer("conv2_block1_out").output

    projection_filters = hp.Choice("projection_filters", [8, 16])
    dense_units = hp.Choice("dense_units", [16, 32])

    layers = tf.keras.layers
    x = layers.Conv2D(projection_filters, 1, activation="relu")(x)
    x = layers.MaxPooling2D(pool_size=4)(x)
    x = layers.Flatten()(x)
    x = layers.Dense(dense_units, activation="relu")(x)
    score = layers.Dense(1, activation="sigmoid")(x)

    model = tf.keras.Model(resnet.input, score, name="resnet50_murmur_detection")
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss="binary_crossentropy",
        metrics=[
            tf.keras.metrics.AUC(curve="PR", name="pr_auc"),
            tf.keras.metrics.Precision(name="precision"),
            tf.keras.metrics.Recall(name="recall"),
        ],
    )
    return model


tuner = kt.GridSearch(
    build_resnet_classifier,
    objective=kt.Objective("val_pr_auc", direction="max"),
    max_trials=4,
    directory="keras_tuner_runs",
    project_name="resnet50_murmur_head",
    overwrite=True,
)

tuner.search(train_ds, validation_data=val_ds, epochs=15)
tuner.results_summary(num_trials=4)

best_hp = tuner.get_best_hyperparameters(num_trials=1)[0]
best_model = tuner.get_best_models(num_models=1)[0]

print("Best head:", best_hp.values)
with open(f"{best_model.name}.txt", "w", encoding="utf-8") as report:
    best_model.summary(print_fn=lambda line: report.write(line + "\n"))
best_model.save(f"{best_model.name}.keras")
```

For evaluation, reuse Section 7 and modify the test_dir accordingly. Replace testing_dataset = load_images(test_dir, shuffle=False) with testing_dataset = load_images(test_dir, shuffle=False).map(prepare_resnet_input).This is going to apply also to the pruned and the quantized ResNet variants: their inputs stay float32 and use the same three-channel preprocessing.

------------------------------------------------------------------------

## 10. Memory and Computational Requirements of Embedded Neural Networks

### 10.1. Why parameter count alone is not sufficient

When preparing a neural network for an embedded system, two fundamental questions must be answered:

1.  How much memory is required to store and execute the model?

2.  How much computation is required to produce a prediction?

These questions are related, but they are not equivalent. A model with fewer parameters can require more operations than a model with more parameters.

**Model storage** includes learned weights and biases. Some layers also retain additional state. For example, Batch Normalization stores moving means and moving variances alongside its learned scale and offset parameters.

**Runtime memory** additionally includes:

- The input tensor.

- Intermediate tensors, often called *activations*, including the outputs of convolutions, activation functions, pooling, and other layers.

- Temporary working buffers used by the implementation.

- Stack space, runtime bookkeeping, and any additional copies of tensors or parameters.

Intermediate tensors can require considerably more memory than the parameters of a small CNN. Residual connections can increase memory requirements because a tensor from an earlier branch must remain available until it is combined with another branch.

During inference, an implementation can reuse memory once a tensor is no longer needed. Therefore, adding the sizes of every layer output does **not** normally give the peak RAM requirement.

### 10.2. Assumptions and units

We will do an estimation of the required memory.

The calculations below use:

- Batch size: **1 image**.

- Parameters and tensors represented as **float32**, requiring 4 bytes per element.

- Ordinary convolutions

- Bias enabled in convolutional and Dense layers.

- Layer configurations from the laboratory code and the supplied model summaries.

- No assumed quantization, operator fusion, or parameter compression.

1 KiB = 1024 bytes; 1 MiB = 1024 KiB.

A tensor containing N float32 elements requires 4\*N bytes.

For example, a (64, 64, 1) float32 input requires 64 \* 64 \* 1 \* 4 = 16,384 bytes = 16 KiB = 0.015625 MiB.

### 10.3. Estimating computational requirements

A useful measure for convolutional and Dense layers is the number of **multiply–accumulate operations**, or **MACs**.

One MAC represents one multiplication and one sum (e.g. : s = s + x\*w).

A common counting convention assigns two floating-point operations (FLOP) to one MAC.

This is a convention for estimating arithmetic work, not an exact CPU instruction count.

A convolution with output height H, output width W, F output channels, C input channels and a K by K kernel performs approximately H times W times F times K times K times C multiply accumulate operations (MACs).

A Dense layer with N inputs and M outputs performs N times M MACs. These counts exclude pooling, activation functions, copies, transposes, address calculations, and library overhead.

The parameter and largest activation figures are not a peak RAM estimate. Several arrays can coexist, and the imported SWAN operators may introduce large intermediate expressions, transposes, or temporary arrays. Compiler behavior can also increase stack requirements. A 1 GB board cannot devote all its RAM to inference because the OS, other opened process and the imported libraries also occupy memory.

MACs do not describe every operation in a network. Max pooling performs comparisons; padding moves or initializes data; activation functions and normalization introduce additional operations. These costs should be identified separately.

**Neither MACs nor FLOPs directly determine execution time.** Execution also depends on the generated implementation, memory access patterns, vectorization, compiler optimizations, and processor characteristics.

The final performance requirement for the task developed in this laboratory takes into account all of the following : loading the .wav recording, the preprocessing, the inference of the CNN

A model must therefore be measured on the actual Raspberry Pi after conversion and compilation.

### 10.4. Memory and operations of individual layers

The following examples each start independently from a (64, 64, 1) tensor.

#### 10.4.1 Conv2D

Consider eight filters with a 3x3 kernel, stride 1, valid padding, and ReLU activation.

The filter takes the following possitions : 1:3, 2:4, … , 62:64. With a 3 by 3 kernel, stride 1, and valid padding, each spatial dimension becomes 64 - 3 + 1 = 62. The output shape is : ((64-3+1), (64-3+1), 80 = (62, 62, 8).

Each filter has nine weights and one bias. The kernel size is 3x3, so there is one weight for each element of the kernel. The input tensor has only one channel. This is where the element “1” which multiplies the product 3\*3 comes from.

No. of parameters = (3 \* 3 \* 1 + 1) \* 8 = 80

The parameter memory is :

80 \* 4 = 320 bytes

The output contains 30752 elements, so the memory occupied by all the elements is :

M = 30,752 \* 4 = 123,008 bytes = 120.125 KiB.

The convolution requires : 62 \* 62 \* 8 \* 3 \* 3 \* 1 = 276768 MACs

Bias application adds one scalar addition per output element, and ReLU requires one comparison with zero per output element. These are not included in the MAC count. Keras applies the convolution, optional bias, and optional activation in that order.

For an ordinary convolution, the general formulas are:

No. of parameters = (K_h \* K_w \* C_in + 1) \* C_out,

MACs = H_out \* W_out \* C_out \* K_h \* K_w \* C_in

The same kernel weights are reused at every spatial position. Increasing image resolution therefore increases computation and activation memory without necessarily increasing parameter storage.

#### 10.4.2 MaxPooling2D

Consider (2 \* 2) pooling, stride 2, and valid padding.

The output is (32 \* 32 \* 1), requiring 32 \* 32 \* 4 = 4096 bytes = 4 KiB

There are no learned parameters and no MACs. A straightforward maximum-of-four calculation uses three comparisons per output: 32 \* 32 \* 3 = 3072 comparisons.

Pooling reduces spatial dimensions independently for each channel.

#### 10.4.3 Flatten

Flatten converts (64 \* 64 \* 1) tensors into vectors of 4096 elements. It does not change their number.

There are no learned parameters or MACs. The logical output still represents 16 KiB of data. If the implementation changes only the tensor’s shape metadata, no additional data buffer is needed. If it copies the data, an additional 16 KiB buffer and memory traffic are required.

Flatten itself is inexpensive, but a large flattened vector can make the following Dense layer expensive.

#### 10.4.4 Dense

Assume that the input is first flattened to 4096 elements and passed to a Dense layer with 32 neurons.

No. of parameters = 4096 \* 32 + 32 = 131104

The parameters require: 131104 \* 4 = 524416 bytes = 512.125 KiB.

The output requires only 32 \* 4=128 bytes.

The required number of calculations :

MACs = 4096 \* 32=131072

There are also 32 bias additions and, if ReLU is used, 32 activation comparisons.

This example assumes **Flatten followed by Dense**. Applying Dense directly to a multidimensional tensor operates along its last axis and is not the same architecture.

#### 10.4.5 Dropout

At inference time, Dropout passes its input through unchanged. It has no learned parameters and requires no random mask or dropout arithmetic.

The logical output remains 64 \* 64 \* 1, or **16 KiB**. An implementation can reuse the input buffer; a separate output copy would require additional memory but is not mathematically necessary.

#### 10.4.6 BatchNormalization

With the default settings, Batch Normalization stores four values per channel:

- Learned scale, (gamma).

- Learned offset, (beta).

- Moving mean, (mu).

- Moving variance, (v).

For one channel, these require 4 \* 4 = 16 bytes. The output has the same shape as the input and represents **16 KiB**.

During inference:\
y = gamma \* (x – mu) / sqrt( v+ epsilon) + beta.

The moving statistics are used instead of calculating statistics from the current batch.

Because these values are fixed during inference, an optimized implementation can precompute:

a = gamma / sqrt(v + epsilon)\
b = beta - a \* mu

and evaluate : y = ax+b

This requires 4096 multiplications and 4096 additions for the example tensor. However, an implementation that evaluates the original expression may perform additional arithmetic, divisions, and square roots.

**Do not assume this optimization or folding into the preceding convolution occurs in SCADE-generated C.** The generated implementation must be inspected or benchmarked.

#### 10.4.7 ZeroPadding2D

Consider one zero-valued border pixel on every side. The output becomes 66 \* 66 \* 1 :\
M_output = 66 \* 66 \* 4 = 17424 bytes.

The layer has no learned parameters and no arithmetic MACs. A materialized output requires copying the 4096 original elements and initializing 260 padding elements.

Zero padding therefore has a memory and data-movement cost even though its arithmetic count is zero.

#### 10.4.8 Add

Add requires at least two input tensors. For two 64 \* 64 \* 1 inputs:\
y_i = x_i + z_i.

The layer has no learned parameters and performs **4096 additions**. Its output represents 16 KiB.

With two separate input buffers and a separate output buffer, the operation requires **48 KiB of live tensor data**. If an input can safely be overwritten, less memory may be needed. In a residual network, the shortcut tensor must remain available until the addition.

### 10.5 The five-convolution and seven-convolution CNNs

Let’s compare the necessary memory and MACs of 2 of the CNNs built previously using the Keras Tuner. One of them uses 5 convolutional layers, while the other uses 7 such layers. For the supplied CNNs, all convolutions use 3x3 kernels, stride 1, valid padding, and the ReLU activation function. Pooling uses 2x2 windows and stride 2. The hidden Dense layer has 32 neurons and ReLU; the final Dense layer which only has one neuron uses the sigmoid activation function.

**Proposed exercise :**

Try to compute the necessary parameters, output memory and MACs analytically, following the examples shown in the previous chapter and check whether the total number of parameters and size of the model match the output of the model.summary() method you already saved in the .txt files.

The following layers are identical in both models. Output memory excludes parameters and any simultaneous input or temporary buffers.

| **Layer** | **Output shape** | **Parameters** | **Output memory (KiB)** | **MACs** |
|----|----|----|----|----|
| conv2d | (62 \* 62 \* 8) | 80 | 120.125 | 276768 |
| conv2d_1 | (60 \* 60 \* 8) | 584 | 112.500 | 2073600 |
| max_pooling2d | (30 \* 30 \* 8) | 0 | 28.125 | 0 |
| conv2d_2 | (28 \* 28 \* 16) | 1,168 | 49.000 | 903168 |
| conv2d_3 | (26 \* 26 \* 16) | 2,320 | 42.250 | 1557504 |
| max_pooling2d_1 | (13 \* 13 \* 16) | 0 | 10.563 | 0 |
| conv2d_4 | (11 \* 11 \* 24) | 3,480 | 11.344 | 418176 |

##### Remaining layers of 70_10_20_KT_cnn_5_convs

| **Layer** | **Output shape** | **Parameters** | **Output memory (KiB)** | **MACs** |
|----|----|----|----|----|
| Final MaxPooling2D | (5 \* 5 \* 24) | 0 | 2.344 | 0 |
| Flatten | 600 | 0 | 2.344, potentially shared | 0 |
| Dense | 32 | 19,232 | 0.125 | 19200 |
| Dropout | 32 | 0 | 0.125, potentially shared | 0 |
| Final Dense | 1 | 33 | 0.003906 | 32 |
| Whole-model total | — | 26897 | — | 5248448 |

Parameter storage is: 26897 \* 4 = 107588 bytes =105.066 KiB.

##### Remaining layers of 70_10_20_KT_cnn_7_convs

| **Layer** | **Output shape** | **Parameters** | **Output memory, KiB** | **MACs** |
|----|----|----|----|----|
| conv2d_5 | (9 \* 9 \* 24) | 5208 | 7.594 | 419904 |
| conv2d_6 | (7 \* 7 \* 24) | 5208 | 4.594 | 254016 |
| Final MaxPooling2D | (3 \* 3 \* 24) | 0 | 0.844 | 0 |
| Flatten | 216 | 0 | 0.844, potentially shared | 0 |
| Dense | 32 | 6944 | 0.125 | 6912 |
| Dropout | 32 | 0 | 0.125, potentially shared | 0 |
| Final Dense | 1 | 33 | 0.003906 | 32 |
| Whole-model total | — | 25025 | — | 5910080 |

Parameter storage is : 25025 \* 4 = 100100 bytes = 97.754 KiB.

##### Why the deeper model has fewer parameters and more computation

The extra convolutions reduce the vector entering the hidden Dense layer from **600 to 216 elements**.

This saves : (600-216) \* 32 = 12288 Dense weights, but introduces 5208 + 5208 = 10416 convolutional parameters.

The net reduction is therefore : 12288 – 10416 = 1872 parameters which take 7488 bytes or approximately 7.313 KiB of storage.

The computational trade-off is different. The extra convolutions require:\
419904 + 254016 = 673920 MACs.

The smaller Dense layer saves only:\
19200 – 6912 = 12288 MACs.

The net increase is:\
673920 – 12288 = 661632 MACs.

The seven-convolution model stores about 6.96% fewer parameters and requires about 12.6% more Conv/Dense MACs per image. Neither ratio is a measured runtime improvement.

This occurs because a convolutional weight is reused at many spatial positions, whereas a Dense weight is used once per image in this architecture.

### 10.6. The truncated ResNet50 model

Unlike the two preceding CNNs, resnet50_murmur_detection receives a 64 x 64 x 3 input. Its input tensor therefore requires 48 KiB instead of 16 KiB.

The saved model retains the ResNet50 stem and first residual block, followed by an 8-filter projection and a 32-unit Dense head. These counts apply to that selected head; another tuner outcome changes the totals.

#### 10.6.1 Convolutional and Dense layers

The calculations use the standard ResNet50 kernel settings: a 7 x 7 initial convolution, 1 x 1 bottleneck/projection convolutions, and a 3 x 3 middle bottleneck convolution.

| **Layer** | **Output shape** | **Parameters** | **Output memory, KiB** | **MACs** |
|----|----|----|----|----|
| conv1_conv, (7 x 7) | (32 x 32 x 64) | 9472 | 256 | 9633792 |
| conv2_block1_1_conv, (1 x 1) | (16 x 16 x 64) | 4160 | 64 | 1048576 |
| conv2_block1_2_conv, (3 x 3) | (16 x 16 x 64) | 36928 | 64 | 9437184 |
| conv2_block1_0_conv, (1 x 1) | (16 x 16 x 256) | 16640 | 256 | 4194304 |
| conv2_block1_3_conv, (1 x 1) | (16 x 16 x 256) | 16640 | 256 | 4194304 |
| Head Conv2D, (1 x 1) | (16 x 16 x 8) | 2056 | 8 | 524288 |
| Hidden Dense | 32 | 4128 | 0.125 | 4096 |
| Final Dense | 1 | 33 | 0.003906 | 32 |
| Subtotal | — | 90,057 | — | 29036576 |

MAC counts use direct dense convolution, including positions involving explicitly padded zeros.

#### 10.6.2 Batch Normalization state

| **Batch Normalization layers** | **Channels per layer** | **Number of layers** | **Total stored values** |
|----|----|----|----|
| conv1_bn, conv2_block1_1_bn, conv2_block1_2_bn | 64 | 3 | 768 |
| conv2_block1_0_bn, conv2_block1_3_bn | 256 | 2 | 2048 |
| Total | — | 5 | 2816 |

Stored model values = 90,057 Conv/Dense parameters + 2,816 Batch Normalization values = 92,873. This matches the supplied model summary, excluding optimizer variables.

Float32 model storage is 92,873 \* 4 = 371,492 bytes = 362.785 KiB.

Batch Normalization’s moving statistics count towards storage even though they are not learned through gradient updates.

#### 10.6.3. Other tensors and operations

| **Operation** | **Output tensor** | **Output memory** | **Additional work** |
|----|----|----|----|
| conv1_pad | (70 x 70 x 3) | 57.422 KiB | Copies and zero initialization |
| pool1_pad | (34 x 34 x 64) | 289 KiB | Copies and zero initialization |
| pool1_pool, (3x3) | (16 x 16 x 64) | 64 KiB | 131072 comparisons |
| Residual Add | (16 x 16 x 256) | 256 KiB | 65536 additions |
| Head pooling, (4 x 4) | (4 x 4 x 8) | 0.5 KiB | 1920 comparisons |
| Flatten | 128 values | 0.5 KiB, potentially shared | Reshape or copy |

Each Batch Normalization or explicit ReLU output has the same shape and logical size as its corresponding input.

The five Batch Normalization layers process **229376 elements** in total. If implemented as precomputed affine transformations, they require 229376 multiplications and 229376 additions. The unfused formula may cost more.

Freezing the backbone reduces training work, but does not remove its weights, activations, or inference operations.

### 10.7. Whole-model comparison

| **Quantity** | **CNN: 5 convolutions** | **CNN: 7 convolutions** | **Truncated ResNet50** |
|----|----|----|----|
| No. of stored parameters | 26,897 | 25,025 | 92,873 |
| Parameter/state memory, float32 | 105.066 KiB | 97.754 KiB | 362.785 KiB |
| Input memory | 16 KiB | 16 KiB | 48 KiB |
| Conv + Dense MACs/image | 5,248,448 | 5,910,080 | 29,036,576 |
| Conv + Dense FLOPs/image, approximately | 10,496,896 | 11,820,160 | 58,073,152 |
| Pooling comparisons/image | 31,512 | 30,360 | 132,992 |
| Largest individual tensor | 120.125 KiB | 120.125 KiB | 289 KiB |

The FLOP row covers **only convolutional and Dense arithmetic**. It is not a total count including normalization, activation functions, residual addition, and data movement.

The truncated ResNet requires approximately **5.53 times** the Conv/Dense MACs of the five-convolution CNN and **4.91 times** those of the seven-convolution CNN. These ratios do not predict the same ratios in execution time.

An exact RAM requirement cannot be obtained from model.summary() alone. It depends on how tensors are allocated, released, copied, and represented in the runtime or generated C code.

### 10.8. Deployment conclusions

Model optimization should preserve acceptable predictive performance while satisfying storage, peak RAM, and execution-time constraints.

The examples demonstrate that:

- Fewer parameters do not necessarily mean fewer operations.

- A parameter-free layer can still consume memory and execution time.

- Reducing the tensor entering Dense can greatly reduce parameter storage.

- Convolutional feature-map sizes strongly influence computation.

- Residual branches require attention to tensor lifetimes.

- Frozen pretrained layers still execute during inference.

These parameter and individual-tensor estimates are smaller than 1 GB, but do not bound total application RAM. The OS, Python libraries, long WAVs, STFT, plot arrays, C temporaries, and stack can dominate. Measure the complete program and leave room for the rest of the system.

On the Raspberry Pi, measuring the complete program, including WAV loading, filtering, spectrogram construction, model-input preparation, and generated C inference is necessary.

------------------------------------------------------------------------

## 11. Apply pruning for optimizing models

Pruning removes or suppresses parts of a trained network. Unstructured pruning sets selected individual weights to zero while retaining the tensor dimensions. Structured channel pruning removes whole convolution filters and the associated downstream connections.

### A small unstructured pruning experiment

Save a copy of the selected float32 model as resnet50_murmur_detection_copy.keras before this experiment. Keep the source unchanged. Run the following weight-masking code, then use the same ResNet input preprocessing and a fixed validation protocol to compare the original and modified models.

``` text

orig_model = keras.models.load_model("resnet50_murmur_detection_copy.keras", compile=False)
for layer in orig_model.layers:
    values = layer.get_weights()
    if values and isinstance(layer, (keras.layers.Conv2D, keras.layers.Dense)):
        kernel = values[0]
        cutoff = np.quantile(np.abs(kernel), 0.50)
        values[0] = np.where(np.abs(kernel) <= cutoff, 0, kernel)
        layer.set_weights(values)
orig_model.save("resnet50_murmur_detection_copy_pruned.keras")
```

This experiment sets approximately half of each Conv2D and Dense kernel to zero; biases and Batch Normalization values are unchanged. Tensor shapes and the dense arithmetic schedule remain unchanged. Without a sparse representation and a runtime that exploits sparsity, neither a speedup nor smaller RAM use follows. The result below is illustrative :

The testing dataset 70/10/20 was used. With Murmur = 1 as the positive class, the historical confusion matrix is \[\[1047, 0\], \[230, 2\]\] (rows true, columns predicted; order Normal, Murmur). Thus TN = 1047, FP = 0, FN = 230, and TP = 2. Murmur recall is 2/232, about 0.86%, although accuracy is 1049/1279, about 82.02%.

Re-evaluate after pruning. Structured channel pruning is a different procedure: remove complete filters, update the corresponding input channels in downstream kernels, preserve compatible residual-branch shapes, rebuild the model, and usually fine-tune it. This laboratory demonstrates unstructured masking only; it does not implement structured pruning or establish a runtime saving.

**Proposed exercise :**

1\. Analyse the inference results of the pruned model. Look especially at the results of the recordings containing murmurs. Did the pruned model lose its capacity to distiguish between the two classes and started to classify all the recordings as normal or is there a split threshold which would allow a better classification than the one obtained using a 0.5 split threshold?

## 12. Quantization as a distinct model optimization technique

Quantization represents values with lower precision, often using an integer value “q”, a scale “s”, and a zero point “z” so that an approximate real value is : s \* (q - z).

The image below is taken from the Ansys SCADE One 2026 R1 documentation. It show the numeric types allowed by SCADE One. This means that the parameters which are currently represented as float32 numbers cannot be reduced to a float16 or float8 representation for optimizing both the storage and computation requirements. The only suitable way to reduce these parameters is to convert them to an integer representation given the fact that in this lab we are going to import the model in SCADE One and generate the equivalent C code.

![](Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/image4.png)

The whole convolutional neural network cannot be fully quantized as it is to integer representations of the elements because it needs to use a Tensorflow Lite converter. Using such a converter would create a .tflite model file which cannot be imported afterwards in SCADE One.

Therefore, a feasible compromise is to use the quantize() Keras method (Documentation : <https://www.tensorflow.org/api_docs/python/tf/keras/quantizers/GPTQConfig?version=stable> / [Keras documentation: Quantizer classes](https://keras.io/api/quantizers/quantizer_classes/)). However, it is not able to quantize the convolutional layers. It can only convert the Dense layers (See "Layer & Model coverage" in [Keras documentation: Quantization in Keras](https://keras.io/guides/quantization_overview/)). We are going to convert the Conv2D layers in Dense layers. A convolution applies the same weighted sum to every small patch of an image. A Dense layer can calculate that weighted sum once we extract the patches. Therefore, we replace each Conv2D with a nested model built from a patch extractor followed by a shared Dense layer. For 1x1 convolutions with stride 1, a Dense layer operates directly on each pixel’s channel vector. Biases, batch normalization, residual operations, and inputs/outputs remain float32, so we will use a mixed-precision model.

Create a copy of the truncated resnet model just in case. Run the following code to convert the float32 parameters of the Dense layers (original and newly created) of the truncated resnet50 model to an int8 representation :

``` text
model_path = Path("resnet50_murmur_detection_copy.keras")
int8_path = model_path.with_name(model_path.stem + "_int8.keras")
QUANTIZE_CONVOLUTIONS = True  # False: quantize only the original Dense layers.

fp32_model = keras.models.load_model(model_path, compile=False)

def clone_for_quantization(layer):
    if QUANTIZE_CONVOLUTIONS and isinstance(layer, keras.layers.Conv2D):
        if layer.groups != 1 or layer.data_format != "channels_last":
            raise ValueError(f"{layer.name}: requires groups=1 and channels_last.")
        if layer.dilation_rate[0] != layer.dilation_rate[1]:
            raise ValueError(f"{layer.name}: requires equal dilation rates.")

        inputs = keras.Input(shape=tuple(layer.input.shape[1:]), dtype="float32")
        # A 1x1, stride-1 convolution already is a Dense operation per pixel.
        if layer.kernel_size == (1, 1) and layer.strides == (1, 1):
            patches = inputs
        else:
            patches = keras.ops.image.extract_patches(
                inputs,
                size=layer.kernel_size,
                strides=layer.strides,
                dilation_rate=layer.dilation_rate[0],
                padding=layer.padding,
                data_format=layer.data_format,
            )

        projection = keras.layers.Dense(
            layer.filters,
            activation=layer.activation,
            use_bias=layer.use_bias,
            trainable=layer.trainable,
            name=layer.name + "_kernel",
        )
        outputs = projection(patches)
        replacement = keras.Model(inputs, outputs, name=layer.name)
        # Conv2D: (height, width, input_channels, output_channels).
        # Dense: (height * width * input_channels, output_channels).
        weights = layer.get_weights()
        projection.set_weights([
            weights[0].reshape(-1, layer.filters), *weights[1:]
        ])
        return replacement

    return layer.__class__.from_config(layer.get_config())

# Clone rather than modifying the original float32 model.
int8_resnet50_model = keras.models.clone_model(
    fp32_model, clone_function=clone_for_quantization
)
for layer in fp32_model.layers:
    if not (QUANTIZE_CONVOLUTIONS and isinstance(layer, keras.layers.Conv2D)):
        int8_resnet50_model.get_layer(layer.name).set_weights(layer.get_weights())

def kernel_layers(model):
    """Include the Dense projections inside the replacement convolution models."""
    for layer in model.layers:
        if isinstance(layer, keras.Model):
            yield from kernel_layers(layer)
        elif isinstance(layer, (keras.layers.Conv2D, keras.layers.Dense)):
            yield layer


# Same preprocessing as training; no calibration dataset is needed by this API.
sample_images, _ = next(iter(
    load_images(val_70, shuffle=False).map(prepare_resnet_input)
))
sample_images = sample_images[:8]
fp32_scores = fp32_model(sample_images, training=False).numpy().ravel()
rewritten_scores = int8_resnet50_model(sample_images, training=False).numpy().ravel()
np.testing.assert_allclose(rewritten_scores, fp32_scores, rtol=1e-4, atol=1e-5)
print("Float32 rewrite check passed.")

int8_resnet50_model.quantize(
    "int8", filters=lambda layer: isinstance(layer, keras.layers.Dense)
)
quantized_scores = int8_resnet50_model(sample_images, training=False).numpy().ravel()
assert np.isfinite(quantized_scores).all()

# Verify actual stored dtypes, rather than relying on the filename.
expected_int8_kernels = sum(
    isinstance(layer, keras.layers.Dense)
    or (QUANTIZE_CONVOLUTIONS and isinstance(layer, keras.layers.Conv2D))
    for layer in fp32_model.layers
)
int8_kernel_count = 0
print(f"{'Kernel layer':<35} {'Type':<10} Dtype")
for layer in kernel_layers(int8_resnet50_model):
    dtype = str(layer.kernel.dtype)
    print(f"{layer.name:<35} {type(layer).__name__:<10} {dtype}")
    if isinstance(layer, keras.layers.Dense):
        assert dtype == "int8", f"{layer.name} was not quantized."
        int8_kernel_count += 1
assert int8_kernel_count == expected_int8_kernels

# This writes a native .keras archive, which load_model() can read directly.
int8_resnet50_model.save(int8_path)
int8_resnet50_model = keras.models.load_model(int8_path, compile=False)
reloaded_scores = int8_resnet50_model(sample_images, training=False).numpy().ravel()
np.testing.assert_allclose(reloaded_scores, quantized_scores, rtol=1e-6, atol=1e-6)
assert sum(
    str(layer.kernel.dtype) == "int8"
    for layer in kernel_layers(int8_resnet50_model)
) == expected_int8_kernels

print(f"Saved and reloaded: {int8_path.resolve()}")
print(f"INT8 kernels: {int8_kernel_count}")
print(f"Original .keras file: {model_path.stat().st_size / 1024:.1f} KiB")
print(f"Quantized .keras file: {int8_path.stat().st_size / 1024:.1f} KiB")
print("Float32 scores:", fp32_scores)
print("INT8 model scores:", reloaded_scores)
print(f"Maximum absolute score difference: {np.max(np.abs(fp32_scores - reloaded_scores)):.6f}")
print("Predicted classes (0=Normal, 1=Murmur):", (reloaded_scores >= 0.5).astype(int))
print("Keras save/reload check passed.")
```

The model was successfully quantized. However, it cannot be converted further into a SCADE One model in order to test it on the Raspberry Pi. If you try to do so, the converter will throw the following error : “AttributeError: 'ExtractPatches' object has no attribute 'dtype'”.

The SCADE One importer documentation (Keras_Importer_Manual.docx)mentions that “Nested models (i.e. a model inside the model) are not supported yet”. The Conv2D layers replacement introduces exactly this unsupported structure, independently of the subsequent quantization.

Even if we only quantized the Dense layers, the model might still not be converted correctly. The current version of the converter appears to extract the kernel and bias and use the standard Dense operator. It does not handle the additional scales and computation required by a quantized Dense layers.

![](Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/image5.png)

**Proposed exercise :**

Run int8_resnet50_model.summary() and check how much smaller the model is right now after quantization. Then, evaluate the model on the 70/10/20 split testing dataset using a 0.5 threshold and compare the results with those of the original truncated resnet50 model.

## 13. Convert the candidate into SCADE One model and generate the C code on the laptop

Up to this point we have explored couple more advanced ways of building machine learning models, how to evaluate them and how to optimize them. We built enough models so we can test them on the Raspberry Pi for a real evaluation. Within this chapter we are going to use the SCADE One importer to convert the Keras models and generate the equivalent C code. We are going to convert and then test the following models : resnet50_murmur_detection and 70_10_20_KT_cnn_7_convs . The model 70_10_20_KT_cnn_7_convs has to be renamed because the SCADE One importer only accepts models whose names start with a letter. Therefore, you can rename it as “cnn_70_10_20_KT_7_convs”

The truncated ResNet50 model was chosen because it has the most complex architecture, but it also needs the most memory and computational power.

The model 70_10_20_KT_cnn_7_convs was chosen because the model trained on the computer used for developing this lab had both the highest precision of the Normal class (87%) and the highest number of true positive classifications (35% : 82 out of 232 test recordings) using a 0.5 split threshold.

For converting the Keras models in SCADE One models and for generating the equivalent C code follow the instructions found within the lab 1 chapters “28. Installing the neural network importer and converting the CNN in a SCADE One model” and “29. Generate the C code equivalent to the SCADE One model”.

## 14. Generate the Python Wrapper on a Windows computer

The chapter “30.1. Generate the Python Wrapper and set up of the environment” in lab1 presented how to generate the python wrapper and to compile the C code generated by SCADE One using the python library ansys.scadeone.core. Although it is a correct implementation, it requires SCADE One to be installed locally. That implementation was meant to be run on a general purpose Windows computer. Running it on a Windows computer generates a .dll library which cannot be run on a Linux machine. The Raspberry Pi uses Raspberry Pi OS which is a Debian Linux distribution.

Therefore, first of all follow the instructions from the chapter mentioned above. After generating the Python Wrapper on the Windows computer the C code generated automatically by SCADE One has to be compiled on the Raspberry Pi as well. This is what we are going to do in a subsequent chapter. We still need the other files generated by the Ansys SCADE One Python module, but the C code which implements the actual functionality of the models needs to be compiled differently. This workflow is necessary for avoiding installing SCADE One on the Raspberry Pi.

## 15. Transfer the application on Raspberry Pi

Within this chapter we are going to export the application prototype implemented so far in Jupyter notebook on the Raspberry Pi as a modular codebase.

You can either use the already existing files from the repository found at <https://github.com/alexp25/scade-labs/tree/main/src/SCADE_AI_labs/raspberry_pi> or create them one by one in your workspace. The repository was already cloned in the setup section in the beginning of the lab.

If you haven’t created your own branch so far for transferring the Keras models from one computer to another, then create it now. Make sure your current branch is “main”. You can check it either by running git status or git branch. Use the command git checkout -b \<new branch name\> for creating the new branch.We need a new branch in this chapter for transferring easily the generated C code to the Raspberry Pi. Keep it off your fork's main branch. Now, add the directories created by SCADE One during the execution of the code generation jobs, commit and push them to your fork (never to the course repository).

Under the lab2 directory move each wrapper under a directory called “Code gen \<model name\>”. Then, commit and push the wrappers to your fork.

In case you wish to create the files manually, start by creating a new directory which you can call “raspberry_pi” where you are going to store the source files.

Create the config.py file. The other files import it for accessing the current configuration.

``` text
"""Edit this file to choose the recording and generated Lab 2 model."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RECORDING_PATH = Path("/home/student/GitHub Projects/scade-labs/src/SCADE_AI_labs/raspberry_pi/recordings/29045_AV_murmur.wav")
MODEL_NAME = "resnet50_murmur_detection"
THRESHOLD = 0.5  # Score >= threshold means Murmur (1); otherwise Normal (0).
TIME_LIMIT_SECONDS = 60.0

# Notebook model names; the renamed Scade One CNN is also registered below.
# No .keras file is loaded on the Pi. Only NATIVE_MODELS can currently be built.
MODEL_NAMES = (
    <insert the names of the models you need to test on the Raspberry Pi>
)

MODELS = {}
for name in MODEL_NAMES:
    is_resnet = name.startswith("resnet50_")
    MODELS[name] = {
        "shape": (64, 64, 3 if is_resnet else 1),  # height, width, channels
        "preprocessing": "resnet" if is_resnet else "grayscale",
        "wrapper_dir": BASE_DIR / "generated" / name,
        "wrapper_module": "model_wrapper",  # module filename without .py
        "operator_class": "ROOT_OPERATOR",  # replace using the generated proxy
        "input_field": "INPUT_FIELD",       # model.inputs.<name>
        "output_field": "OUTPUT_FIELD",     # model.outputs.<name>
        "output_index": 0,  # use None if the wrapper returns a scalar
        "stack_mb": 64,  # native CNN stack; tune after inspecting generated C
    }

# These two models now have complete generated C jobs in the repository.
NATIVE_MODELS = {
    "<name of the model converted in C without the extension>": {
        "job": "<name of the directory where the code was generated>",
        "output_field": "<name of the output variable in the SCADE One model> ",
    },
}

for name, native in NATIVE_MODELS.items():
    MODELS[name].update({
        "wrapper_dir": BASE_DIR / "generated" / name,
        "wrapper_module": f"Wrapper_{name}",
        "operator_class": f"{name}_{name}",
        "input_field": "input_layer",
        "output_field": native["output_field"],
    })
```

Create a file called preprocessing.py. It loads and filters the WAV, generates its spectrogram using librosa, and resizes and normalizes the image for the selected model.

``` text
"""Audio preprocessing follows Lab 1; model input values follow Lab 2."""

import librosa
import librosa.display
import matplotlib
matplotlib.use("Agg")  # The Pi can run without a desktop/display.
import matplotlib.pyplot as plt
import numpy as np
from scipy import signal as signalpy

def load_recording(path):
    """Use the same loader as Lab 1, preserving the WAV's sample rate."""
    samples, sample_rate = librosa.load(path, sr=None)
    if samples.size == 0 or not np.isfinite(samples).all():
        raise ValueError("The recording must contain finite audio samples.")
    return samples, sample_rate

def butter_low_pass(samples, sample_rate, cutoff_freq, order, outputType):
    """The Butterworth helper from lab1.ipynb."""
    max_freq = sample_rate / 2
    cutoff_freq_norm = cutoff_freq / max_freq
    b, a = signalpy.butter(order, cutoff_freq_norm, btype="low")
    s = signalpy.lfilter(b, a, samples).astype(outputType)
    return s

def filter_recording(samples, sample_rate):
    """Apply the same filter settings as Lab 1."""
    if sample_rate <= 1200:
        raise ValueError("The 600 Hz filter needs a sample rate above 1200 Hz.")
    return butter_low_pass(samples, sample_rate, 600, 11, np.float32)

def spectrogram_db(samples):
    """Use Lab 1's librosa STFT and amplitude-to-dB calls."""
    n_fft = 8192
    hop_length = 512
    win_length = 8192
    D = librosa.stft(samples, n_fft=n_fft, hop_length=hop_length, win_length=win_length)
    S = np.abs(D)
    S_dB = librosa.amplitude_to_db(S, ref=np.max)
    return S_dB

def render_spectrogram(spectrum, sample_rate):
    """Plot as in Lab 1, returning RGB pixels instead of saving a PNG."""
    # Matplotlib expects inches: 6x4 at 100 dpi gives the intended 600x400 px.
    figure = plt.figure(figsize=(6, 4), dpi=100)
    try:
        librosa.display.specshow(spectrum, sr=sample_rate, x_axis="time", y_axis="linear")
        plt.colorbar(format="%+2.0f dB")
        plt.title("Spectrogram")
        plt.tight_layout()
        plt.ylim(0, 1000)
        figure.canvas.draw()
        return np.asarray(figure.canvas.buffer_rgba())[:, :, :3].copy()
    finally:
        plt.close(figure)

def resize_bilinear(image, size):
    """TensorFlow-style bilinear resize: half-pixel centers, no antialiasing."""
    height, width = size
    y = (np.arange(height, dtype=np.float32) + 0.5) * (image.shape[0] / height) - 0.5
    x = (np.arange(width, dtype=np.float32) + 0.5) * (image.shape[1] / width) - 0.5
    y = np.clip(y, 0, image.shape[0] - 1)
    x = np.clip(x, 0, image.shape[1] - 1)
    y0, x0 = y.astype(int), x.astype(int)
    y1 = np.minimum(y0 + 1, image.shape[0] - 1)
    x1 = np.minimum(x0 + 1, image.shape[1] - 1)
    wy, wx = (y - y0).astype(np.float32)[:, None], (x - x0).astype(np.float32)[None, :]
    top = image[y0[:, None], x0].astype(np.float32)
    top += (image[y0[:, None], x1] - top) * wx
    bottom = image[y1[:, None], x0].astype(np.float32)
    bottom += (image[y1[:, None], x1] - bottom) * wx
    return top + (bottom - top) * wy

def prepare_model_input(rgb_image, model_config):
    """Match Lab 2's PNG grayscale decoding, resizing and model normalization."""
    # libpng's integer BT.601 conversion, as used by TensorFlow decode_png.
    rgb = rgb_image.astype(np.uint32)
    gray = ((rgb[..., 0] * 9797 + rgb[..., 1] * 19234 + rgb[..., 2] * 3737) >> 15)
    gray = resize_bilinear(gray, model_config["shape"][:2]) / np.float32(255)
    if model_config["preprocessing"] == "resnet":
        # prepare_resnet_input: grayscale [0,1] -> RGB [0,255] -> BGR means.
        image = np.repeat((gray * np.float32(255))[..., None], 3, axis=2)
        image -= np.array([103.939, 116.779, 123.68], dtype=np.float32)
    else:
        image = gray[..., None]
    return np.ascontiguousarray(image, dtype=np.float32)
```

Create a file called inference.py. Loads the model’s Python proxy, transfers the input tensor, and executes the compiled C model in a worker thread. Also provides score-to-label conversion.

``` text
"""Small adapter for Lab 1's generated PyScadeOne proxy interface."""

import ctypes
import importlib
from pathlib import Path
import sys
import threading
from time import perf_counter

import numpy as np

def classify(score, threshold):
    """All selected Lab 2 models return one float32 sigmoid Murmur score."""
    if not np.isfinite(score) or not 0 <= score <= 1:
        raise ValueError(f"Expected a sigmoid score in [0, 1], got {score}.")
    return int(score >= threshold)

def run_inference(image, model_config):
    """Load, reset and cycle the generated operator in a larger-stack thread."""
    if image.shape != tuple(model_config["shape"]):
        raise ValueError(f"Expected {model_config['shape']}, got {image.shape}.")
    wrapper_dir = Path(model_config["wrapper_dir"])
    if not wrapper_dir.is_dir():
        raise FileNotFoundError(
            f"Generated wrapper folder is missing: {wrapper_dir}. "
            "Add the ARM64 wrapper/library and set its names in config.py."
        )
    result = {}

    def worker():
        try:
            started = perf_counter()
            sys.path.insert(0, str(wrapper_dir))
            try:
                module = importlib.import_module(model_config["wrapper_module"])
            finally:
                sys.path.pop(0)
            operator = getattr(module, model_config["operator_class"])()
            operator.reset()
            result["model_loading"] = perf_counter() - started

            started = perf_counter()
            height, width, channels = image.shape
            tensor_type = ctypes.c_float * channels * width * height
            tensor = tensor_type.from_buffer_copy(np.ascontiguousarray(image, dtype=np.float32))
            # A misspelled name must not silently leave the native input unset.
            getattr(operator.inputs, model_config["input_field"])
            setattr(operator.inputs, model_config["input_field"], tensor)
            operator.cycle()
            output = getattr(operator.outputs, model_config["output_field"])
            index = model_config["output_index"]
            result["score"] = float(output if index is None else output[index])
            result["inference"] = perf_counter() - started
        except Exception as error:
            result["error"] = error

    previous_size = threading.stack_size()
    try:
        threading.stack_size(model_config["stack_mb"] * 1024 * 1024)
        thread = threading.Thread(target=worker)
        thread.start()
    finally:
        threading.stack_size(previous_size)
    thread.join()
    if "error" in result:
        raise result["error"]
    return result
```

Create a file named run.py. It is the main entry point. It runs the complete classification pipeline and reports the result, stage timings, total time, and peak memory usage.

``` text
"""Run once: python3 run.py. Edit config.py first."""

from time import perf_counter

STARTED = perf_counter()  # Before importing NumPy, SciPy, Matplotlib or the proxy.

def main():
    import resource
    import sys

    import config
    from inference import classify, run_inference
    from preprocessing import (
        filter_recording, load_recording, prepare_model_input,
        render_spectrogram, spectrogram_db,
    )

    timings = {"Imports/configuration": perf_counter() - STARTED}
    model_config = config.MODELS[config.MODEL_NAME]

    started = perf_counter()
    samples, sample_rate = load_recording(config.RECORDING_PATH)
    duration = len(samples) / sample_rate
    timings["WAV loading"] = perf_counter() - started

    started = perf_counter()
    samples = filter_recording(samples, sample_rate)
    timings["Filtering"] = perf_counter() - started

    started = perf_counter()
    spectrum = spectrogram_db(samples)
    del samples
    rgb_image = render_spectrogram(spectrum, sample_rate)
    del spectrum
    timings["Spectrogram/plot"] = perf_counter() - started

    started = perf_counter()
    image = prepare_model_input(rgb_image, model_config)
    del rgb_image
    timings["Resize/normalization"] = perf_counter() - started

    started = perf_counter()
    prediction = run_inference(image, model_config)
    timings["Wrapper load/reset"] = prediction["model_loading"]
    timings["Input transfer/C inference"] = prediction["inference"]
    timings["Thread overhead"] = max(
        0, perf_counter() - started - prediction["model_loading"] - prediction["inference"]
    )
    label = classify(prediction["score"], config.THRESHOLD)
    total = perf_counter() - STARTED
    peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_mb = peak_rss / (1024 * 1024 if sys.platform == "darwin" else 1024)

    print(f"Result: {('Normal', 'Murmur')[label]} ({label})")
    print(f"Murmur score: {prediction['score']:.6f}; threshold: {config.THRESHOLD}")
    print(f"Model: {config.MODEL_NAME}")
    print(f"Recording: {duration:.2f} s, {sample_rate} Hz")
    for stage, seconds in timings.items():
        print(f"  {stage:<26} {seconds:8.3f} s")
    print(f"Total (imports through result): {total:.3f} s")
    print(f"{config.TIME_LIMIT_SECONDS:g}-second target: "
          f"{'PASS' if total <= config.TIME_LIMIT_SECONDS else 'FAIL'} "
          f"(limit {config.TIME_LIMIT_SECONDS:g} s)")
    print(f"Peak process RAM: {peak_mb:.1f} MiB")
    return label

if __name__ == "__main__":
    main()
```

## 16. Generate the Python Wrapper and compile the generated C code on Raspberry Pi

### 16.1. Install the compiler and Python libraries

sudo apt update

sudo apt install python3-venv python3-pip libsndfile1 python3-numpy python3-scipy python3-matplotlib

Distribution packages provide the main scientific libraries without compiling them on the Pi. We will also need the library Librosa, but it is not available in the Debian Bookworm/Trixie package suites. It will be installed in the further steps differently.

### 16.2. Create the Python environment :

cd ~/\<rest of the path\>/scade-labs/src/SCADE_AI_labs/raspberry_pi

python3 -m venv --system-site-packages .venv

.venv/bin/python -m pip install --upgrade pip

.venv/bin/python -m pip install librosa

. .venv/bin/activate

python3 -c "import numpy, scipy, matplotlib, librosa; print('Imports OK')"

If pip cannot find a compatible wheel, record the failing package, python3 --version, uname -m, and /etc/os-release. Check the official librosa installation guidance before changing the environment. Avoid attempting large source builds on the 1 GB board. Do not use sudo pip or bypass OS package management.

--system-site-packages allows the environment to reuse packages installed

through apt. The explicit .venv/bin/python -m pip commands install into

the project environment, even if it has not been activated yet.

For a separate environment without system packages, create a regular venv

and run its Python with -m pip install --only-binary=:all: -r requirements.txt. The file requirements.txt should have the following contents :

``` text
numpy>=1.20
scipy>=1.7
matplotlib>=3.5
librosa>=0.10
```

### 16.3. Check and compile both models

Create build_models.py with the following code. This version reads the actual source wrapper names from config.py and preserves the generated originals:

``` text
"""Compile the two supplied C models and prepare local Python proxy copies."""

import argparse
import subprocess
import sys

from config import BASE_DIR, NATIVE_MODELS

REPO_DIR = BASE_DIR.parents[2]
PROJECTS_DIR = REPO_DIR / "docs/SCADE_AI_labs/ScadeOne_NN-importer_v0.3-beta"

def build_model(name, check_only=False):
    settings = NATIVE_MODELS[name]
    project = PROJECTS_DIR / name
    code_dir = project / "jobs" / settings["job"] / "out/code"
    module = f"Wrapper_{name}"
    original = BASE_DIR.parent / "lab2" / f"Code gen {name}" / module
    sources = sorted(code_dir.glob("*.c"))
    resources = [project / "resources/constants.c", project / "keras_lib/resources/math_imported.c"]
    required = resources + [
        original / "swan_config.h", original / f"{module}.py",
        original / "swan_cg_files.txt", code_dir / f"{name}_{name}.h",
    ]
    for path in required:
        if not path.is_file():
            raise FileNotFoundError(f"Missing build input: {path}")
    # The manifest lists the complete generated C/header set, not just the root.
    for filename in (original / "swan_cg_files.txt").read_text().splitlines():
        if not (code_dir / filename).is_file() and not (original / filename).is_file():
            raise FileNotFoundError(f"Missing generated file: {code_dir / filename}")
    if not sources:
        raise FileNotFoundError(f"No generated C sources in {code_dir}")

    proxy = (original / f"{module}.py").read_text()
    old_library = f'"{module}.dll"'
    old_return = "self.cycle_fct.restype = ctypes.c_void_p"
    if proxy.count(old_library) != 1 or proxy.count(old_return) != 1:
        raise ValueError(f"Proxy format changed; inspect {original / (module + '.py')}")
    print(f"{name}: all inputs present ({len(sources) + len(resources)} C files)", flush=True)
    if check_only:
        return

    if sys.platform == "linux":
        extension = ".so"
        link_options = ["-shared", "-Wl,-z,defs"]
    elif sys.platform == "darwin":
        # Useful for local verification; this output is not a Raspberry Pi binary.
        extension = ".dylib"
        link_options = ["-dynamiclib"]
    else:
        raise RuntimeError("Run the native build on Linux (Pi) or macOS (local check).")

    destination = BASE_DIR / "generated" / name
    destination.mkdir(parents=True, exist_ok=True)
    library = destination / f"lib{module}{extension}"
    command = [
        "gcc", "-std=c99", "-O2", "-fPIC", *link_options,
        "-I", str(code_dir), "-I", str(original),
        *map(str, sources + resources), "-lm", "-o", str(library),
    ]
    # gcc compiles the translation units sequentially, limiting build RAM.
    print(f"Compiling {name} with gcc -O2 for {sys.platform}...", flush=True)
    subprocess.run(command, check=True)

    # Adapt a fresh local copy; never edit the original Ansys-generated files.
    proxy = proxy.replace(old_library, f'"{library.name}"').replace(
        old_return, "self.cycle_fct.restype = None"
    )
    proxy = proxy.replace(
        "# generated by PyScadeOne Wrapper 1.0",
        "# generated by PyScadeOne Wrapper 1.0\n"
        "# Local library path and void return adapted by build_models.py.", 1,
    )
    (destination / f"{module}.py").write_text(proxy)
    print(f"Built: {library}", flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=tuple(NATIVE_MODELS), help="Default: build both models")
    parser.add_argument("--check", action="store_true", help="Check files without compiling or writing")
    args = parser.parse_args()
    for name in ([args.model] if args.model else NATIVE_MODELS):
        build_model(name, args.check)

if __name__ == "__main__":
    main()
```

From the raspberry_pi directory, with the virtual environment active :

``` text
python3 build_models.py --check
python3 build_models.py
```

The first command checks the required files without writing any output.

The second compiles both models sequentially and automatically prepares copies of the Python proxies. No manual changes to the wrappers or their fields are needed.

To compile a single model:

python3 build_models.py --model \<model name\>

The script locates the repository relative to its own location. It uses:

\- all sources from \`\<SCADE One project\>/jobs/\<job\>/out/code/\`;

\- \`\<project\>/resources/constants.c\`, containing the weights/constants;

\- \`\<project\>/keras_lib/resources/math_imported.c\`;

\- the generated headers and \`swan_config.h\` from the original wrapper.

The projects are under \`docs/SCADE_AI_labs/ScadeOne_NN-importer_v0.3-beta/\`. The original wrappers are under \`src/SCADE_AI_labs/lab2/Code gen \<model\>/Wrapper\_\<model\>/\`. The check includes the \`swan_cg_files.txt\` manifest; if a file is missing, the script reports its path. In that case, check that the job files were also committed and pushed to your fork, then update the copy on the Pi.

The two \`Wrapper\_\*.c\` files contain auxiliary allocation functions with Windows-specific syntax. The proxies for these two stateless models call the models' C functions directly; those auxiliary functions are not needed in the Linux library and are excluded from compilation. The original C, Python, DLL, and Ansys header files remain unchanged

The outputs have the following structure:

On Linux, the generated files are:

generated/

cnn_70_10_20_KT_7_convs/

libWrapper_cnn_70_10_20_KT_7_convs.so

Wrapper_cnn_70_10_20_KT_7_convs.py

resnet50_murmur_detection/

libWrapper_resnet50_murmur_detection.so

Wrapper_resnet50_murmur_detection.py

\`\`\`

The proxy copies use the new library instead of the Windows DLL and set \`restype = None\`, matching the C functions declared as \`void\`. The input/output interfaces, \`reset()\`, and \`cycle()\` are preserved. These outputs are ignored locally through \`.gitignore\` and rebuilt on each device.

### 16.4. Check the pipeline and calls to the real C code

Create a file called “check_pipeline.py’ which uses synthetic audio and a stub proxy to check preprocessing, tensor transfer, threshold handling, and reporting. Then, run the file.

``` text
"""Local smoke checks, using synthetic audio and a stub proxy, not a real CNN."""

import contextlib
import io
from pathlib import Path
import sys
import tempfile

import numpy as np
import soundfile as sf  # Test WAV writer only; the runtime loads using librosa.
import librosa
from scipy import signal

import config
from inference import classify, run_inference
from preprocessing import (
    filter_recording, load_recording, prepare_model_input,
    render_spectrogram, spectrogram_db,
)

def main():
    sample_rate = 4000
    time = np.arange(sample_rate * 3) / sample_rate
    samples = (0.2 * np.sin(2 * np.pi * 100 * time)
               + 0.1 * np.sin(2 * np.pi * 1400 * time)).astype(np.float32)
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        wav_path = folder / "recording.wav"
        for subtype in ("PCM_16", "PCM_24", "FLOAT"):
            sf.write(wav_path, np.column_stack([samples, samples / 2]), sample_rate, subtype=subtype)
            mono, rate = load_recording(wav_path)
            assert rate == sample_rate and mono.dtype == np.float32
            np.testing.assert_allclose(mono, samples * 0.75, atol=4e-5)
            expected, expected_rate = librosa.load(wav_path, sr=None)
            np.testing.assert_array_equal(mono, expected)
            assert rate == expected_rate
        print("PASS: WAV PCM16/PCM24/float, stereo-to-mono, original sample rate")

        filtered = filter_recording(mono, rate)
        b, a = signal.butter(11, 600 / (rate / 2), btype="low")
        notebook_filtered = signal.lfilter(b, a, mono).astype(np.float32)
        np.testing.assert_allclose(filtered, notebook_filtered, rtol=1e-5, atol=1e-7)
        np.testing.assert_array_equal(filtered, notebook_filtered)
        print("PASS: exact notebook butter/lfilter agreement at 4 kHz")

        spectrum = spectrogram_db(filtered)
        expected_spectrum = librosa.amplitude_to_db(
            np.abs(librosa.stft(notebook_filtered, n_fft=8192, hop_length=512, win_length=8192)),
            ref=np.max,
        )
        np.testing.assert_array_equal(spectrum, expected_spectrum)
        assert spectrum.shape == (4097, 1 + len(filtered) // 512)
        assert np.isfinite(spectrum).all() and spectrum.min() >= -80.001
        np.testing.assert_allclose(spectrogram_db(np.zeros(8192, dtype=np.float32)), 0)
        rgb = render_spectrogram(spectrum, sample_rate)
        assert rgb.shape == (400, 600, 3) and rgb.dtype == np.uint8
        cnn = prepare_model_input(rgb, config.MODELS["70_10_20_cnn_2_blocks"])
        resnet = prepare_model_input(rgb, config.MODELS["resnet50_murmur_detection_copy_int8"])
        assert cnn.shape == (64, 64, 1) and cnn.dtype == np.float32
        assert cnn.flags.c_contiguous and 0 <= cnn.min() <= cnn.max() <= 1
        assert resnet.shape == (64, 64, 3) and resnet.dtype == np.float32
        np.testing.assert_allclose(resnet, cnn * 255 - [103.939, 116.779, 123.68], atol=1e-5)
        print("PASS: spectrogram, silence, plot size, CNN/ResNet float32 tensors")

        # This temporary proxy only checks the adapter API and HWC memory order.
        # It performs no native inference and says nothing about model accuracy.
        module_name = "pipeline_check_proxy"
        (folder / f"{module_name}.py").write_text(
            "from types import SimpleNamespace\n"
            "class Operator:\n"
            "    def __init__(self):\n"
            "        self.inputs = SimpleNamespace(image=None)\n"
            "        self.outputs = SimpleNamespace(score=[0.0])\n"
            "        self.ready = False\n"
            "    def reset(self):\n"
            "        self.ready = True\n"
            "    def cycle(self):\n"
            "        assert self.ready\n"
            "        image = self.inputs.image\n"
            "        assert image[1][2][0] == 0.75\n"
            "        assert image[1][2][1] == 0.25\n"
            "        assert image[1][2][2] == 0.5\n"
            "        self.outputs.score[0] = image[1][2][0]\n",
            encoding="utf-8",
        )
        profile = dict(config.MODELS["resnet50_murmur_detection"],
                       wrapper_dir=folder, wrapper_module=module_name,
                       operator_class="Operator", input_field="image", output_field="score")
        image = np.zeros(profile["shape"], dtype=np.float32)
        image[1, 2] = [0.75, 0.25, 0.5]
        result = run_inference(image, profile)
        assert result["score"] == 0.75
        assert classify(result["score"], 0.5) == 1
        assert [classify(score, 0.5) for score in (0, 0.499, 0.5, 1)] == [0, 0, 1, 1]
        for bad in (float("nan"), float("inf"), -0.1, 1.1):
            try:
                classify(bad, 0.5)
            except ValueError:
                pass
            else:
                raise AssertionError("Invalid sigmoid score accepted")
        try:
            run_inference(image, dict(profile, input_field="wrong_name"))
        except AttributeError:
            pass
        else:
            raise AssertionError("Worker error did not propagate")
        print("PASS: stub proxy reset/cycle, HWC transfer, labels, worker errors")

        # Exercise reporting with the real audio/image pipeline and a stub score.
        import run
        original_path = config.RECORDING_PATH
        original_profile = config.MODELS[config.MODEL_NAME]
        original_inference = sys.modules["inference"].run_inference
        try:
            config.RECORDING_PATH = wav_path
            config.MODELS[config.MODEL_NAME] = profile
            sys.modules["inference"].run_inference = lambda image, model: {
                "score": 0.75, "model_loading": 0.001, "inference": 0.001,
            }
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                assert run.main() == 1
            report = output.getvalue()
            for text in ("Result: Murmur (1)", "Total (imports through result):", "Peak process RAM:"):
                assert text in report
        finally:
            config.RECORDING_PATH = original_path
            config.MODELS[config.MODEL_NAME] = original_profile
            sys.modules["inference"].run_inference = original_inference
            sys.modules.pop(module_name, None)
        assert not any(name in sys.modules for name in ("tensorflow", "keras"))
        print("PASS: integrated runner/report with stub inference; librosa preprocessing without TensorFlow/Keras")
    print("ALL CHECKS PASSED (synthetic audio/stub proxy; real C and Pi timing unverified)")

if __name__ == "__main__":
    main()
```

Create a file called “check_native.py” which loads the **real C libraries**, transfers one float32 image filled with zeros to each model, and calls each model through its wrapper in a thread with a configured stack. It checks that the score is finite and in \[0, 1\]. A “PASS” result confirms that the call works; it does not measure classification accuracy or performance on a real recording.

``` text
"""Call the real compiled models with zero input; this is not an accuracy test."""

import argparse

import numpy as np

from config import MODELS, NATIVE_MODELS, THRESHOLD
from inference import classify, run_inference

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=tuple(NATIVE_MODELS), help="Default: check both models")
    args = parser.parse_args()
    for name in ([args.model] if args.model else NATIVE_MODELS):
        profile = MODELS[name]
        image = np.zeros(profile["shape"], dtype=np.float32)
        result = run_inference(image, profile)
        classify(result["score"], THRESHOLD)  # Reject NaN/Inf/out-of-range scores.
        print(f"PASS: {name}; real C returned score {result['score']:.6f}")
    print("Native calls passed. Accuracy and Raspberry Pi performance require separate checks.")

if __name__ == "__main__":
    main()
```

Run the command python3 check_native.py

You can check a single model:

python3 check_native.py --model \<model name\>

### 16.5. Copy the WAV and select the model

Create a “recordings” directory under the directory “raspberry_pi” and copy an unfiltered heart sounds .wav recording from the dataset in it. Adjust the RECORDING_PATH parameter in config.py accordingly. Then, set the parameter MODEL_NAME according to which model you want to use.

The entire recording is loaded at its original sample rate as float32 mono.

### 16.6. Run classification and measure time and memory

python3 run.py

or

/usr/bin/time -v python3 run.py

The report includes the Normal (0)/Murmur (1) class, score, model, recording

duration, stage timings, and peak process memory.

The internal timer starts before library imports and includes WAV loading,

filtering, STFT/plotting, resizing/normalization, native library loading,

reset, thread setup, input copying, and inference. It stops after the class

has been determined, before reporting and process shutdown. The 60-second

target is reported, not enforced by interrupting execution.

To assess the duration of the \*\*entire process\*\*, read these fields in the

\`/usr/bin/time -v\` report:

\- \`Elapsed (wall clock) time\`: must be at most 60 seconds;

\- \`Maximum resident set size\`: peak resident memory, in KiB on Linux.

The first run may include Matplotlib font caches or librosa/Numba

initialization. Keep that result and repeat the runs in fresh processes

for both models.

The transfer function form of the low pass filter may cause, just like in lab 1, instability at high sample rates. The WAV, complex STFT, dB matrix, and plot mesh occupy memory proportional to the recording duration and sample rate. The native thread stack is configurable through \`stack_mb\` (initially 64 MiB). There is no memory/time guarantee for arbitrarily large recordings.

**Proposed Exercises :**

1\. Analyse how much time and how much mamory it took to run the full application using each candidate model. Did they fit the constraints?

2\. What other optimization techniques could you do in order to make the models even more efficient for running them on the Raspberry Pi? Are they worth it?

------------------------------------------------------------------------

## Final Questions

Choose one answer for each question, then select **Check Answers**. Each question has exactly one correct answer.

<div id="scade-ai-quiz">
  <fieldset class="quiz-q" data-correct="b">
    <legend>1. Why can a small weight file still cause excessive RAM use after code generation?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q1" value="a"><span>A. The archive size fixes the maximum RAM used by the application.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q1" value="b"><span>B. Activations, temporary arrays, native stack, and Python preprocessing also use RAM.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q1" value="c"><span>C. Layers with no trainable parameters cannot allocate memory.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="c">
    <legend>2. You measure 0.1 seconds for a TensorFlow forward pass and 20 seconds for the complete Pi application. Which conclusion is justified?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q2" value="a"><span>A. Generated C inference alone must take exactly 20 seconds.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q2" value="b"><span>B. The difference proves that every C implementation is slower than TensorFlow.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q2" value="c"><span>C. The intervals cover different work; time preprocessing, loading, transfer, and C inference separately.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="a">
    <legend>3. How does structured channel pruning differ from writing zeros into a dense weight tensor?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q3" value="a"><span>A. It removes channels and updates connected tensor shapes; zero masking leaves those dimensions intact.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q3" value="b"><span>B. It only changes the decision threshold after inference.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q3" value="c"><span>C. It always preserves predictions without any need to evaluate the model.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="b">
    <legend>4. How much memory does a 64 by 64 by 1 float32 input tensor contain?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q4" value="a"><span>A. 16 MiB.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q4" value="b"><span>B. 16 KiB.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q4" value="c"><span>C. 64 KiB.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="c">
    <legend>5. For Murmur = 1, a confusion matrix is [[1047, 0], [230, 2]], with true classes in rows. What is Murmur recall?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q5" value="a"><span>A. 1047 / 1279, about 81.9%.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q5" value="b"><span>B. 2 / (2 + 0), or 100%.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q5" value="c"><span>C. 2 / (2 + 230), about 0.86%.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="a">
    <legend>6. Which data should determine the decision threshold before the final test report?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q6" value="a"><span>A. Validation data, using a stated selection objective.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q6" value="b"><span>B. Final test data, choosing whichever threshold gives the best test result.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q6" value="c"><span>C. The filename of the largest model archive.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="b">
    <legend>7. What can be concluded from replacing half of the stored dense kernel entries with zeros?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q7" value="a"><span>A. Inference must become twice as fast.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q7" value="b"><span>B. The tensors are sparser, but a speedup requires an implementation that exploits that sparsity.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q7" value="c"><span>C. The number of tensor elements has been halved.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="a">
    <legend>8. What happens to the retained ResNet backbone during inference when its layers are frozen?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q8" value="a"><span>A. Its retained operations still execute; freezing prevents training updates.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q8" value="b"><span>B. Its convolutions are skipped and only the new head runs.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q8" value="c"><span>C. Its activations no longer require memory.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="b">
    <legend>9. A quantized model saves and reloads successfully in Keras. What does that establish?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q9" value="a"><span>A. It will import correctly into every Scade One importer version.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q9" value="b"><span>B. The checked Keras save/reload path works; importer support and numerical equivalence need separate checks.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q9" value="c"><span>C. The complete Pi process will meet 60 seconds.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="c">
    <legend>10. Which artifact must replace a Windows DLL for native execution on the Pi in this lab?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q10" value="a"><span>A. The same x86-64 DLL with a .so filename.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q10" value="b"><span>B. The original .keras file loaded by ctypes.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q10" value="c"><span>C. A shared library compiled for the Pi Linux ARM64 environment.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <fieldset class="quiz-q" data-correct="a">
    <legend>11. What is a useful check before comparing Keras and generated C execution times?</legend>
    <label class="quiz-option"><input type="radio" name="lab2-q11" value="a"><span>A. Compare scores for identical preprocessed tensors and inspect differences and class disagreements.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q11" value="b"><span>B. Check only that both output filenames contain the same model name.</span></label>
    <label class="quiz-option"><input type="radio" name="lab2-q11" value="c"><span>C. Compare scores produced from different recordings.</span></label>
    <p class="quiz-feedback"></p>
  </fieldset>
  <div class="quiz-actions">
    <button id="quiz-submit" type="button">Check Answers</button>
    <button id="quiz-reset" type="button" hidden>Try Again</button>
    <span id="quiz-score" role="status" aria-live="polite"></span>
  </div>
</div>
