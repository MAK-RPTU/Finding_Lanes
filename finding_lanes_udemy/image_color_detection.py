import cv2
import numpy as np
import math
from PIL import Image #opens an image file and returns an object and allows to save, manipulate and save various image formats

# from util import get_limits

def get_limits(color):

    c = np.uint8([[color]])  # here insert the bgr values which you want to convert to hsv
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)

    lowerLimit = hsvC[0][0][0] - 10, 100, 100
    upperLimit = hsvC[0][0][0] + 10, 255, 255

    lowerLimit = np.array(lowerLimit, dtype=np.uint8)
    upperLimit = np.array(upperLimit, dtype=np.uint8)

    return lowerLimit, upperLimit


def calculate_distance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2

    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance

red = [0, 81, 255]
yellow = [0, 255, 255]  # yellow in BGR colorspace
blue = [255, 0, 0]
green = [0, 255, 0]

# cap = cv2.VideoCapture(0)
img = cv2.imread('bricks.png')
# hsvImage = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

ref_points = [(15 , 600)]

while True:
    # _, hsvImage = cap.read()

    # hsvImage = cv2.cvtColor(hsvImage, cv2.COLOR_BGR2HSV)
    img = cv2.imread('bricks.png')
    hsvImage = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    for point in ref_points:
        center = (int(point[0]), int(point[1]))
        cv2.circle(img, center, radius=3, color=(0, 0, 255), thickness=5)

    # lowerLimit_r, upperLimit_r = get_limits(color=red) #get_limits command not extracting perfect limits for red
    lowerLimit_r = np.array([100, 34, 0])
    upperLimit_r = np.array([179, 255, 255])
    lowerLimit_y, upperLimit_y = get_limits(color=yellow)
    print("lower limit: ", lowerLimit_y, "Upper limit: ", upperLimit_y)
    lowerLimit_b, upperLimit_b = get_limits(color=blue)
    lowerLimit_g, upperLimit_g = get_limits(color=green)
    # print(lowerLimit_r)
    # print(upperLimit_r)

    mask_r = cv2.inRange(hsvImage, lowerLimit_r, upperLimit_r)
    mask_y = cv2.inRange(hsvImage, lowerLimit_y, upperLimit_y)
    mask_b = cv2.inRange(hsvImage, lowerLimit_b, upperLimit_b)
    mask_g = cv2.inRange(hsvImage, lowerLimit_g, upperLimit_g)

    cv2.imshow('mask', mask_r)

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
        # print(x1, y1, x2, y2)
        centre_r = [(int(x1+(abs(x2-x1)/2)), int(y1+(abs(y2-y1)/2)))]
        img = cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2) # The color of box boundary is green (0,255,0) and thickness is 5
        cv2.putText(img, "Red", (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0))
        distance = calculate_distance(centre_r[0],ref_points[0])
        for point in centre_r:
            center = (point[0], point[1])
            img = cv2.circle(img, center, radius=3, color=(255, 0, 0), thickness=3)
        cv2.putText(img, f"{int(distance)}", (int(((x1+(abs(x2-x1)/2))+15)/2), int(((y1+(abs(y2-y1)/2))+600)/2)), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0),2)

    if bbox_y is not None:
        x1, y1, x2, y2 = bbox_y
        # points = [(100, 200), (300, 400), (500, 600)] #Random points
        centre_y = [(int(x1+(abs(x2-x1)/2)), int(y1+(abs(y2-y1)/2)))]
        img = cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2) # The color of box boundary is green (0,255,0) and thickness is 5
        cv2.putText(img, "Yellow", (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0))
        distance = calculate_distance(centre_y[0],ref_points[0])
        for point in centre_y:
            center = (point[0], point[1])
            cv2.circle(img, center, radius=3, color=(255, 0, 0), thickness=3)
        cv2.putText(img, f"{int(distance)}", (int(((x1+(abs(x2-x1)/2))+15)/2), int(((y1+(abs(y2-y1)/2))+600)/2)), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0),2)

    if bbox_g is not None:
        x1, y1, x2, y2 = bbox_g
        # print(x1, y1, x2, y2)
        centre_g = [(int(x1+(abs(x2-x1)/2)), int(y1+(abs(y2-y1)/2)))]
        img = cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2) # The color of box boundary is green (0,255,0) and thickness is 5
        cv2.putText(img, "Green", (x1, y1), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0))
        distance = calculate_distance(centre_g[0],ref_points[0])
        for point in centre_g:
            center = (point[0], point[1])
            cv2.circle(img, center, radius=3, color=(255, 0, 0), thickness=3)
        cv2.putText(img, f"{int(distance)}", (int(((x1+(abs(x2-x1)/2))+15)/2), int(((y1+(abs(y2-y1)/2))+600)/2)), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0),2)

# Draw lines between the reference point and centre points
    other_points = [(centre_y[0]), (centre_r[0]), (centre_g[0])]
    for point in other_points:
        cv2.line(img, ref_points[0], point, (255, 0, 0), thickness=2)



    cv2.imshow('original_image', img)
    cv2.imshow('hsvImage', hsvImage)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# cap.release() #Releasing the vidoe capture frames

cv2.destroyAllWindows()
