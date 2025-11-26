from absl.logging import flush
from keras.src.utils import load_img, img_to_array

# Probar distintas dimesiones para encontrar balance entre reduccion de operaciones y calidad de rasgos identificadores
# de la imagen
width, height = 600, 600
file = "pastel2.webp"

image = load_img(file, target_size=(width, height))
print(image.size)
print(image.mode)

imageArray = img_to_array(image)
print(imageArray.shape)

file = open("imageArray.csv", "w")
for i in imageArray:
    for j in i:
        file.write(str(j[0]) + ",")
    file.write("\n")

file,flush()
file.close()
