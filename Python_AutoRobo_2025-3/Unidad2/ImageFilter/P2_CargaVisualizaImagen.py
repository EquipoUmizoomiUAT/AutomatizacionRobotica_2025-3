from matplotlib import pyplot as plt
from keras.src.utils import load_img

# Probar distintas dimesiones para encontrar balance entre reduccion de operaciones y calidad de rasgos identificadores
# de la imagen
width, height = 2160, 2160
file = "pastel.jpg"

image = load_img(file, target_size=(width, height))
print(image.size)
print(image.mode)

plt.imshow(image, cmap='gray')
plt.imshow(image)
plt.xticks([]), plt.yticks([])
plt.show()