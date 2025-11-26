import os
from keras import optimizers, backend as K
from keras.models import Sequential
from keras.layers import Dropout, Flatten, Dense, Convolution2D, MaxPooling2D
from keras.src.legacy.preprocessing.image import ImageDataGenerator

K.clear_session()

trainingData = "../CNN/F01_Training"
validationData = "../CNN/F02_Validation"

#Parameters
epochs = 10
batch_size = 5         #numero de imagenes que toma para hacer iteraciones
trainingSteps = 35      # Max = TotalTrainingImages / BatchSize
validationSteps = 15   # Max = TotalValidationImages / BatchSize
imageHeight, imageWidth = 300, 300

kernel1 = (8, 8) #filtro para verse mas difuminado
kernel2 = (3, 2)
kernel3 = (3, 3)

# Must be powers of 2
totalKernels1 = 48
totalKernels2 = 64
totalKernels3 = 128

stride = (2, 2)

classes = 3

learningRate = 0.0005

trainingDatagen = ImageDataGenerator(
    rescale=1./255,
    shear_range=0.3,
    zoom_range=0.3,
    vertical_flip=True,
    horizontal_flip=True,
)

validationDatagen = ImageDataGenerator(
    rescale=1./255,
)

trainingImages = trainingDatagen.flow_from_directory(
    trainingData,
    target_size=(imageHeight, imageWidth),
    batch_size=batch_size,
    class_mode="categorical",
    color_mode="grayscale",
)

validationImages = validationDatagen.flow_from_directory(
    validationData,
    target_size=(imageHeight, imageWidth),
    batch_size=batch_size,
    class_mode="categorical",
    color_mode="grayscale",
)

### Convolutional Neural Network ###

cnn = Sequential()

# Layers
# Can be added or removed, and change order
# At least 1 layer of Convolution2D required

cnn.add(Convolution2D(totalKernels1, kernel1, padding="same", input_shape=(imageHeight, imageWidth, 1), activation="relu"))
cnn.add(MaxPooling2D(pool_size=stride))

#cnn.add(Convolution2D(totalKernels1, kernel1, padding="same", input_shape=(imageHeight, imageWidth, 1), activation="relu"))
cnn.add(MaxPooling2D(pool_size=stride))

cnn.add(Convolution2D(totalKernels1, kernel1, padding="same", input_shape=(imageHeight, imageWidth, 1), activation="relu"))
#cnn.add(MaxPooling2D(pool_size=stride))

#cnn.add(Convolution2D(totalKernels1, kernel1, padding="same", input_shape=(imageHeight, imageWidth, 1), activation="relu"))


cnn.add(Flatten())

cnn.add(Dense(256, activation="relu"))

cnn.add(Dropout(0.2)) # Value between 0.2 - 0.6 (recommended)

cnn.add(Dense(classes, activation="softmax"))

cnn.compile(loss="categorical_crossentropy", optimizer="adam", metrics=["accuracy"])

cnn.fit(trainingImages, steps_per_epoch=trainingSteps, epochs=epochs, validation_data=validationImages, validation_steps=validationSteps)

dir = "../CNN/models/"
if not os.path.exists(dir):
    os.makedirs(dir)

cnn.save(dir + "model.keras")
cnn.save_weights(dir + "pesos.weights.h5")