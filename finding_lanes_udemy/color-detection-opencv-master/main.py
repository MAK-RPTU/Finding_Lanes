import cv2
import numpy as np
from PIL import Image

# from util import get_limits

def get_limits(color):

    c = np.uint8([[color]])  # here insert the bgr values which you want to convert to hsv
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)

    lowerLimit = hsvC[0][0][0] - 10, 100, 100
    upperLimit = hsvC[0][0][0] + 10, 255, 255

    lowerLimit = np.array(lowerLimit, dtype=np.uint8)
    upperLimit = np.array(upperLimit, dtype=np.uint8)

    return lowerLimit, upperLimit


red = [0, 0, 255]
yellow = [0, 255, 255]  # yellow in BGR colorspace
blue = [255, 0, 0]
green = [0, 255, 0]

cap = cv2.VideoCapture(0)
while True:
    _, frame = cap.read()

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lowerLimit_r, upperLimit_r = get_limits(color=red)
    lowerLimit_y, upperLimit_y = get_limits(color=yellow)
    lowerLimit_b, upperLimit_b = get_limits(color=blue)
    lowerLimit_g, upperLimit_g = get_limits(color=green)

    mask_r = cv2.inRange(hsvImage, lowerLimit_r, upperLimit_r)
    mask_y = cv2.inRange(hsvImage, lowerLimit_y, upperLimit_y)
    mask_b = cv2.inRange(hsvImage, lowerLimit_b, upperLimit_b)
    mask_g = cv2.inRange(hsvImage, lowerLimit_g, upperLimit_g)

    mask_rr = Image.fromarray(mask_r)
    mask_yy = Image.fromarray(mask_y)
    mask_bb = Image.fromarray(mask_b)
    mask_gg = Image.fromarray(mask_g)

    bbox_r = mask_rr.getbbox()
    bbox_y = mask_yy.getbbox()
    bbox_b = mask_bb.getbbox()
    bbox_g = mask_gg.getbbox()


    if bbox_r is not None:
        x1, y1, x2, y2 = bbox_r
        print(x1, y1, x2, y2)
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2) # The color of box boundary is green (0,255,0) and thickness is 5
        cv2.putText(frame, "Red", (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0))

    if bbox_y is not None:
        x1, y1, x2, y2 = bbox_y
        print(x1, y1, x2, y2)
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2) # The color of box boundary is green (0,255,0) and thickness is 5
        cv2.putText(frame, "Yellow", (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0))


    if bbox_g is not None:
        x1, y1, x2, y2 = bbox_g
        print(x1, y1, x2, y2)
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2) # The color of box boundary is green (0,255,0) and thickness is 5
        cv2.putText(frame, "Green", (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0))

    cv2.imshow('frame', frame)



    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()

cv2.destroyAllWindows()
