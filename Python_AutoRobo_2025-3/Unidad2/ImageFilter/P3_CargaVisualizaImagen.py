from keras.src.utils import load_img, img_to_array

# Probar distintas dimesiones para encontrar balance entre reduccion de operaciones y calidad de rasgos identificadores
# de la imagen
width, height = 2160, 2160
file = "pastel2.webp"

image = load_img(file, target_size=(width, height))
print(image.size)
print(image.mode)

imageArray = img_to_array(image)
print(imageArray.shape)

for i in imageArray:
    for j in i:
        print(str(j[0]) + ",", end="")
    print()