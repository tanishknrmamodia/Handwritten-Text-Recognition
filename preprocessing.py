"""Segment horizontal handwriting into lines using ink projection."""
import cv2
import numpy as np
from PIL import Image, ImageOps

def split_lines(image, single_line=False):
    image = ImageOps.exif_transpose(image).convert('RGB')
    if single_line:
        return [image]
    gray = np.asarray(image.convert('L'))
    _, ink = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    active = (ink > 0).sum(axis=1) >= max(2, int(gray.shape[1]*0.003))
    rows = np.flatnonzero(active)
    if not len(rows):
        return []
    # Merge nearby ink bands, including detached dots and ascenders.
    gap = max(5, round(gray.shape[0]*0.012))
    bands = np.split(rows, np.where(np.diff(rows)>gap)[0]+1)
    crops = []
    for band in bands:
        if len(band)<3: continue
        y0, y1 = max(0,int(band[0])-6), min(gray.shape[0],int(band[-1])+7)
        xs = np.flatnonzero((ink[y0:y1]>0).any(axis=0))
        if len(xs):
            crops.append(image.crop((max(0,int(xs[0])-10),y0,min(gray.shape[1],int(xs[-1])+11),y1)))
    return crops
