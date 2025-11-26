from keras.src.utils import load_img

# Probar distintas dimesiones para encontrar balance entre reduccion de operaciones y calidad de rasgos identificadores
# de la imagen
width, height = 2160, 2160
file = "pastel2.webp"

image = load_img(file, target_size=(width, height))
print(image.size)
print(image.mode)
image.show()