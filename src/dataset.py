from pathlib import Path
import cv2
import numpy as np

def read_image(path):
    img = cv2.imread(str(path))
    if img is None:
        raise FileNotFoundError(f'Could not read image: {path}')
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img
