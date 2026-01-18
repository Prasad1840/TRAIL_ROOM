import mediapipe as mp
import cv2

mp_selfie = mp.solutions.selfie_segmentation

def segment_body(image):
    segmenter = mp_selfie.SelfieSegmentation(model_selection=1)
    result = segmenter.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    mask = result.segmentation_mask > 0.5
    return mask
