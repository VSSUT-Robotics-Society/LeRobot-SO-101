import cv2
import numpy as np

aruco = cv2.aruco
if hasattr(aruco, 'getPredefinedDictionary'):
    dictionary = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
else:
    dictionary = aruco.Dictionary_get(aruco.DICT_4X4_50)

if hasattr(aruco, 'generateImageMarker'):
    marker = aruco.generateImageMarker(dictionary, 0, 400, borderBits=1)
else:
    marker = aruco.drawMarker(dictionary, 0, 400, borderBits=1)

padded = cv2.copyMakeBorder(marker, 56, 56, 56, 56, cv2.BORDER_CONSTANT, value=255)
rgb = cv2.cvtColor(padded, cv2.COLOR_GRAY2BGR)
out = '/home/kamal/le_robot_ws/src/le_robot_world/textures/aruco_0.png'
cv2.imwrite(out, rgb)
print('Saved:', out, rgb.shape)