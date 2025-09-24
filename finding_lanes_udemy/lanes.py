import cv2
import numpy as np
import matplotlib.pyplot as plt


def make_coordinates(image, line_parameters):
    slope, intercept = line_parameters
    # print(image.shape) #It represents height, width , number of channels in an array
    y1 = image.shape[0]
    y2 = int(y1*(3/5))
    x1 = int((y1 - intercept)/slope)
    x2 = int((y2 - intercept)/slope)
    return np.array([x1, y1, x2, y2])


def average_slope_intercept(image, lines): # For Optimizing
    left_fit = []
    right_fit = []
    for line in lines:
        x1, y1, x2, y2 = line.reshape(4)
        parameters = np.polyfit((x1, x2), (y1, y2), 1)
        # print(parameters)# It prints slope in the first column and y intercept in the second column
        slope = parameters[0] #lines on the left side have negative slope and right side have positive slope
        intercept = parameters[1]
        if slope < 0:
            left_fit.append((slope, intercept))
        else:
            right_fit.append((slope, intercept))
    print(left_fit) #It print all values of slope and intercepts on the left side of image
    print(right_fit)#It print all values of slope and intercepts on the right side image
    left_fit_average = np.average(left_fit, axis=0)
    right_fit_average = np.average(right_fit, axis=0)
    # print(left_fit_average) #it gives a single array of left fit describing a slope and intercept of single line
    # print(right_fit_average) #it gives a single array of right fit describing a slope and intercept of single line
    left_line = make_coordinates(image, left_fit_average)
    right_line = make_coordinates(image, right_fit_average)
    return np.array([left_line, right_line])

def canny(image): #Edge detection by removing noise and smoothing the image
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)# To reduce computation and with less effort with 1 channel convert RGB to grayscale
    blur =cv2.GaussianBlur(gray, (5, 5), 0)#We define 5*5 kernel function to remove noise and smooth image using Gaussian blur
    canny = cv2.Canny(blur,50,150) # Edge detection using Canny(image, low_threshold, high_threshold) canny function computes gradient by taking derivative of x & y in our image
    return canny

def display_lines(image, lines):
    line_image = np.zeros_like(image)
    if lines is not None:
        for line in lines:
            # print(line) #We can see that its a 2D - array represnting (x1,y1,x2,y2)
            x1, y1, x2, y2 = line.reshape(4)
            cv2.line(line_image, (x1, y1), (x2, y2), (255, 0, 0), 10) # (B, R, G) it gives blue color since B is 255 and  LAST ARGUMENT 10 is thickness of line
    return line_image

def region_of_interest(image):
    height = image.shape[0]
    polygons = np.array([[(200, height), (1100, height), (550, 250)]])
    mask = np.zeros_like(image)
    cv2.fillPoly(mask, polygons, 255)
    masked_image = cv2.bitwise_and(image, mask)# isolate the region of interest by bitwise and operation of pixel intensities
    # return mask
    return masked_image

# Hough transform to detect straight lines (y=mx+b) in our image space by representing in Hough space with m & b corresponding to x & y
# There are infinite number of lines passsing through a pointso we need a best fit describing our data that intersects at one point
# The slope of vertical line is infinite so we need more robust way to represent it. We can use equation of line in polar coordinates i.e p= x cos(theta) + y sin(theta)


##############      For single image use below fragmant ###################
image = cv2.imread('C:\\Users\\MAK\\Desktop\\finding_lanes\\test_image.jpg')#here we have image data in matrix arrays
lane_image = np.copy(image)
canny_image = canny(lane_image)
cropped_image = region_of_interest(canny_image)
lines = cv2.HoughLinesP(cropped_image, 2, np.pi/180, 100, np.array([]), minLineLength=40, maxLineGap=5) # Houghlines(image, p, theta in radians, threshold). p is number of bins so smaller the bins the more precise but not so small bcz it will take more time to run
averaged_lines = average_slope_intercept(lane_image, lines)
# line_image = display_lines(lane_image, lines)
line_image = display_lines(lane_image, averaged_lines)#To avoid our image populated by hough lines in above command we use averaged lines
combo_image = cv2.addWeighted(lane_image, 0.8, line_image, 1, 1) #take the sum of our color image i.e lane image  with line image ny taking 0.8 and 1 as weights to the image
# cv2.imshow('result', image)
# cv2.imshow('result', gray)
# cv2.imshow('result', blur)
cv2.imshow('result', canny_image)
cv2.waitKey(0)
# cv2.imshow("result", region_of_interest(canny_image))
# cv2.waitKey(0)
cv2.imshow("result", region_of_interest(cropped_image))
cv2.waitKey(0)
# cv2.imshow("result", line_image)
cv2.imshow("result", combo_image)
# plt.imshow(canny)
# plt.show()
cv2.waitKey(0)#it displays image for specified amount of milliseconds
######################################################################


# cap = cv2.VideoCapture("test2.mp4")
# while(cap.isOpened()):
#     _, frame = cap.read()
#     canny_image = canny(frame)
#     cropped_image = region_of_interest(canny_image)
#     lines = cv2.HoughLinesP(cropped_image, 2, np.pi/180, 100, np.array([]), minLineLength=40, maxLineGap=5) # Houghlines(image, p, theta in radians, threshold). p is number of bins so smaller the bins the more precise but not so small bcz it will take more time to run
#     averaged_lines = average_slope_intercept(frame, lines)
#     line_image = display_lines(frame, averaged_lines)#To avoid our image populated by hough lines in above command we use averaged lines
#     combo_image = cv2.addWeighted(frame, 0.8, line_image, 1, 1) #take the sum of our color image i.e lane image  with line image ny taking 0.8 and 1 as weights to the image
#     cv2.imshow("result", combo_image)
#     if cv2.waitKey(1) & 0xFF == ord('q'):#it displays image for specified amount of milliseconds and exits if we press q key on keyboard
#         break
# cap.release()
# cv2.destroyAllWindows() #to close the current open windows
