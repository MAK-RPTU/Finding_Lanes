import cv2
import numpy as np

cv2.namedWindow('Track')
cv2.resizeWindow('Track', 700, 512)

def track(x):
    pass
    # print(x) #Here we can print the values on terminal window by moving the track bar

# The below HSV range is an assumption
cv2.createTrackbar('hue min', 'Track', 100, 179, track)
cv2.createTrackbar('hue max', 'Track', 179, 179, track)
cv2.createTrackbar('sat min', 'Track', 34, 255, track)
cv2.createTrackbar('sat max', 'Track', 255, 255, track)
cv2.createTrackbar('val min', 'Track', 0, 255, track)
cv2.createTrackbar('val max', 'Track', 255, 255, track)

# The below HSV range is tuned for Blue color using Trackbar
# cv2.createTrackbar('hue min', 'Track', 61, 179, track)
# cv2.createTrackbar('hue max', 'Track', 138, 179, track)
# cv2.createTrackbar('sat min', 'Track', 0, 255, track)
# cv2.createTrackbar('sat max', 'Track', 255, 255, track)
# cv2.createTrackbar('val min', 'Track', 130, 255, track)
# cv2.createTrackbar('val max', 'Track', 186, 255, track)

img = cv2.imread('bricks.png')
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# cv2.namedWindow("win1", cv2.WINDOW_NORMAL)
# cv2.resizeWindow('win1', 500, 500)
# cv2.imshow('win1', img)
# cv2.imshow('win1', hsv_img)
# cap = cv2.VideoCapture(0)

while True:
    # _, frame = cap.read()
    # hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    # hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    h_min = cv2.getTrackbarPos('hue min', 'Track')
    h_max = cv2.getTrackbarPos('hue max', 'Track')
    s_min = cv2.getTrackbarPos('sat min', 'Track')
    s_max = cv2.getTrackbarPos('sat max', 'Track')
    v_min = cv2.getTrackbarPos('val min', 'Track')
    v_max = cv2.getTrackbarPos('val max', 'Track')
    # print(f'H_min : {h_min} H_max : {h_max} S_min : {s_min} S_max : {s_max} V_min : {v_min} V_min : {v_min}')

    # mask
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    # mask = cv2.inRange(hsv_img, lower, upper) #Mask for one image only
    # mask2 = cv2.inRange(hsv_frame, lower, upper) # Mask for images from video capture
    # det_obj = cv2.bitwise_and(frame, frame, mask= mask2)
    mask2 = cv2.inRange(hsv_img, lower, upper) # Mask for images from video capture
    # det_obj = cv2.bitwise_and(img, img, mask= mask2)


    cv2.namedWindow("Mask", cv2.WINDOW_NORMAL)
    cv2.resizeWindow('Mask', 500, 500)
    # cv2.imshow('Mask', mask)
    cv2.imshow('Mask', mask2)
    cn = cv2.findContours(mask2.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
    if len(cn) > 0:
        blue_area = max(cn, key=cv2.contourArea)
        (xg, yg, wg, hg) = cv2.boundingRect(blue_area)
        cv2.rectangle(img, (xg, yg), (xg+wg, yg+hg), (0, 255, 0), 3)
        print('Object Detected')
    #         # cv2.imshow('original_image', img)
    #         # cv2.imshow('Mask', mask)
        cv2.imshow('original_image', img)
        cv2.imshow('Mask', mask2)
        # cv2.imshow('Mask', det_obj)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cv2.waitKey(0)
