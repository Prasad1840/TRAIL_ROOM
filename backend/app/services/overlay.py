import cv2
import numpy as np
from app.services.pose import get_pose_landmarks

def generate_tryon(user_image_file, tshirt_name):
    user_img = cv2.imdecode(
        np.frombuffer(user_image_file.file.read(), np.uint8),
        cv2.IMREAD_COLOR
    )

    landmarks = get_pose_landmarks(user_img)
    if not landmarks:
        return "Pose not detected"

    h, w, _ = user_img.shape

    left_shoulder = landmarks[11]
    right_shoulder = landmarks[12]

    x1 = int(left_shoulder.x * w)
    x2 = int(right_shoulder.x * w)
    y = int(left_shoulder.y * h)

    tshirt = cv2.imread(f"assets/tshirts/{tshirt_name}", cv2.IMREAD_UNCHANGED)

    width = abs(x2 - x1)
    tshirt = cv2.resize(tshirt, (width, int(width * 1.2)))

    overlay = user_img.copy()
    for c in range(3):
        overlay[y:y+tshirt.shape[0], x1:x1+tshirt.shape[1], c] = (
            tshirt[:,:,c] * (tshirt[:,:,3]/255.0) +
            overlay[y:y+tshirt.shape[0], x1:x1+tshirt.shape[1], c] *
            (1 - tshirt[:,:,3]/255.0)
        )

    output_path = "output/result.png"
    cv2.imwrite(output_path, overlay)
    return output_path
