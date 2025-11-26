import cv2
import mediapipe as mp
import time
import numpy as np

mpHands = mp.solutions.hands
hands = mpHands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)
mpDraw = mp.solutions.drawing_utils

# Video capture setup
cap = cv2.VideoCapture(1)
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

# Counter variables
fingerCounter = 0
lastUpdateTime = time.time()
displayFingers = 0

# Landmark indices for fingertips
# Thumb, Index, Middle, Ring, Pinky
tipIds = [4, 8, 12, 16, 20]

while True:
    success, img = cap.read()
    if not success or img is None or img.size == 0:
        print("Failed to read from camera, skipping frame.")
        continue

    # Flip image for mirror effect
    img = cv2.flip(img, 1)

    # Convert image to RGB for Mediapipe
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Ensure the image is contiguous in memory
    imgRGB = np.ascontiguousarray(imgRGB)

    try:
        results = hands.process(imgRGB)
    except Exception as e:
        print(f"Error processing image: {e}")
        continue

    # Check for hand landmarks
    if results.multi_hand_landmarks:
        for handIndex, handLms in enumerate(results.multi_hand_landmarks):
            # Draw landmarks on the image
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

            fingersUp = []

            # Get landmark list for the detected hand
            lmList = []
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])

            if lmList:
                # Check handedness
                hand_label = results.multi_handedness[handIndex].classification[0].label

                # Check for thumb
                if len(lmList) > tipIds[0]:
                    if hand_label == "Right":
                        # For right hand: thumb tip (4) should be to the right of thumb knuckle (3)
                        if lmList[tipIds[0]][1] < lmList[tipIds[0] - 1][1]:
                            fingersUp.append(1)
                        else:
                            fingersUp.append(0)
                    elif hand_label == "Left":
                        # For left hand: thumb tip (4) should be to the left of thumb knuckle (3)
                        if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]:
                            fingersUp.append(1)
                        else:
                            fingersUp.append(0)
                else:
                    fingersUp.append(0)

                # Check for other four fingers (same logic for both hands)
                for id in range(1, 5):
                    if len(lmList) > tipIds[id] and len(lmList) > tipIds[id] - 2:
                        # Check if the tip of the finger is higher (lower y-value) than the knuckle below it
                        if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
                            fingersUp.append(1)
                        else:
                            fingersUp.append(0)
                    else:
                        fingersUp.append(0)

                displayFingers = fingersUp.count(1)

    currentTime = time.time()
    if currentTime - lastUpdateTime >= 1:
        fingerCounter += displayFingers
        lastUpdateTime = currentTime
        displayFingers = 0

    # Display the number of fingers detected
    cv2.putText(img, f'Dedos: {displayFingers}', (10, 30), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

    # Display the main counter
    cv2.putText(img, f'Contador: {fingerCounter}', (10, 70), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

    # Show the final image
    cv2.imshow("Finger Counter", img)

    # Break loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()