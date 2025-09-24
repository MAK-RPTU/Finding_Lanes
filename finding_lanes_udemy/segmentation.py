import cv2
import numpy as np

# Load the image
image = cv2.imread("bricks.png")

# Convert the image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply thresholding to create a binary image
_, threshold = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# Perform morphological operations to remove noise and fill holes
kernel = np.ones((3, 3), np.uint8)
opening = cv2.morphologyEx(threshold, cv2.MORPH_OPEN, kernel, iterations=2)
sure_bg = cv2.dilate(opening, kernel, iterations=3)
sure_fg = cv2.erode(opening, kernel, iterations=3)
sure_fg = cv2.threshold(sure_fg, 0, 255, cv2.THRESH_BINARY)[1]

# Perform distance transformation
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
_, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
sure_fg = np.uint8(sure_fg)
#
# Find unknown regions
unknown = cv2.subtract(sure_bg, sure_fg)
#
# Label markers for watershed algorithm
_, markers = cv2.connectedComponents(sure_fg)
markers += 1
markers[unknown == 255] = 0
#
# Apply Watershed algorithm
markers = cv2.watershed(image, markers)
image[markers == -1] = [255, 0, 0]  # Assign label to feature 1 (blue)
# image[markers == 1] = [0, 255, 0]   # Assign label to feature 2 (green)
# image[markers == 1] = [0, 255, 0]   # Assign label to feature 2 (green)
image[markers == 2] = [0, 0, 255]   # Assign label to feature 3 (red)

# Display the image with assigned labels
cv2.imshow("Image with Labels", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
