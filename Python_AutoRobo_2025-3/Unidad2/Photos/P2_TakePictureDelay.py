import cv2
import os

# --- Parameters ---
photoLimit = 600
photoDelayFrames = 30
outputFolder = "Pictures"

# --- Setup ---
cam = cv2.VideoCapture(1)
faceClassifier = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
if not os.path.exists(outputFolder):
    os.makedirs(outputFolder)

# --- Counters ---
photoCount = 0
frameCount = 0


def detectFaces(image):
    """Detects and returns a list of faces in an image."""
    grayImage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = faceClassifier.detectMultiScale(grayImage, 1.1, 5, minSize=(40, 40))
    return faces


while photoCount < photoLimit:
    result, image = cam.read()
    if not result:
        print("No image detected. Please! try again")
        break

    # Make a copy of the original image for displaying the live feed
    displayImage = image.copy()

    # --- Face detection
    facesDetected = detectFaces(image)

    # --- Photo capture logic
    if len(facesDetected) > 0:
        # Increment counter only when a face is detected
        frameCount += 1

        # Draw the rectangle on the DISPLAY image only
        for (x, y, w, h) in facesDetected:
            cv2.rectangle(displayImage, (x, y), (x + w, y + h), (0, 255, 0), 2)

        if frameCount >= photoDelayFrames:
            # We've reached the delay, save the photo
            photoName = f"Victor_{photoCount:04d}.png"
            photoPath = os.path.join(outputFolder, photoName)

            # Save the face portion from the original 'image'
            x, y, w, h = facesDetected[0]
            faceImage = image[y:y + h, x:x + w]
            resizedFace = cv2.resize(faceImage, (400, 400), interpolation=cv2.INTER_CUBIC)
            cv2.imwrite(photoPath, resizedFace)

            print(f"Photo saved: {photoPath}")
            photoCount += 1
            frameCount = 0

    # --- Display the live camera feed with the rectangle
    cv2.imshow("Camara_Principal", displayImage)

    # --- Essential waitKey to process events and update the window
    if cv2.waitKey(1) == ord("q"):
        break

# --- Cleanup ---
cam.release()
cv2.destroyAllWindows()
print("Process finished.")