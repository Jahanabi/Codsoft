from deepface import DeepFace
import cv2
import os
import threading

# ==============================
# Configuration
# ==============================

DATABASE_PATH = "dataset"

WINDOW_NAME = "Face Detection & Recognition"

CAMERA_INDEX = 0

FRAME_SKIP = 5

# ==============================
# Webcam
# ==============================

cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print("Unable to access webcam.")
    exit()

print("Camera Started Successfully")

frame_count = 0

display_name = "Detecting..."

recognition_running = False


# ==============================
# Recognition Function
# ==============================

def recognize_face(frame):

    global display_name
    global recognition_running

    try:

        temp_image = "temp.jpg"

        cv2.imwrite(temp_image, frame)

        result = DeepFace.find(
            img_path=temp_image,
            db_path=DATABASE_PATH,
            enforce_detection=False,
            silent=True
        )

        if len(result) > 0:

            dataframe = result[0]

            if len(dataframe) > 0:

                identity = dataframe.iloc[0]["identity"]

                person_name = os.path.basename(
                    os.path.dirname(identity)
                )

                display_name = person_name

            else:
                display_name = "Unknown"

        else:
            display_name = "Unknown"

    except Exception:

        display_name = "Unknown"

    recognition_running = False


# ==============================
# Main Loop
# ==============================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    if frame_count % FRAME_SKIP == 0 and not recognition_running:

        recognition_running = True

        threading.Thread(
            target=recognize_face,
            args=(frame.copy(),),
            daemon=True
        ).start()
            # Display recognized name
    cv2.putText(
        frame,
        f"Name: {display_name}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Detect faces for drawing rectangles
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(60, 60)
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            display_name,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    cv2.imshow(WINDOW_NAME, frame)

    key = cv2.waitKey(1)

    if key & 0xFF == ord("q"):
        break

cap.release()

cv2.destroyAllWindows()

if os.path.exists("temp.jpg"):
    os.remove("temp.jpg")