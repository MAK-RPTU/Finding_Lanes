import cv2
import matplotlib.pyplot as plt
# Load the image
image = cv2.imread('bricks.png')

# Define the ROI coordinates (left, top, width, height)
roi_x = 100
roi_y = 100
roi_width = 300
roi_height = 200

# Extract the ROI from the image
roi = image[roi_y:roi_y+roi_height, roi_x:roi_x+roi_width]

# Calculate the center of the ROI
roi_center_x = roi_x + roi_width / 2
roi_center_y = roi_y + roi_height / 2

# Calculate the scaling factors
scale_x = 2.0 / roi_width
scale_y = 2.0 / roi_height

# Iterate over the pixels in the ROI
for y in range(roi_height):
    for x in range(roi_width):
        # Map the pixel coordinates to the normalized range [-1, 1]
        normalized_x = (x - roi_center_x) * scale_x
        normalized_y = (y - roi_center_y) * scale_y

        # Do something with the normalized coordinates
        # For example, draw a circle at each pixel
        cv2.circle(roi, (x, y), 1, (255, 0, 0), -1)

# Show the modified ROI
cv2.imshow('Modified ROI', roi)
cv2.imshow('original', image)
plt.imshow(image)
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()
