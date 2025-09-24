import cv2
import numpy as np

# Read the image
image = cv2.imread('bricks.png')

# Get the image dimensions

# Define the translation parameters
dx = 50  # translation in the x-axis
dy = 50  # translation in the y-axis

# Create the transformation matrix
M = np.float32([[1, 0, dx], [0, 1, dy]])

# Apply the translation transformation
transformed_image = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))

# Mark the original and transformed points on the image
cv2.circle(image, (100, 100), 5, (0, 0, 255), -1)  # original point
cv2.circle(transformed_image, (100 + dx, 100 + dy), 5, (0, 255, 0), -1)  # transformed point

# Display the original and transformed images
cv2.imshow("Original Image", image)
cv2.imshow("Transformed Image", transformed_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
# In this example, we calculate the x and y offsets by dividing the width and height of the image by 2. Then, we create a copy of the image and subtract the x_offset from the blue channel (index 0) and the y_offset from the green channel (index 1). This shifts the origin to the center of the image. Finally, we display the modified image using cv2.imshow().
#
# Note that this example assumes the image has three channels (BGR). If your image has a different number of channels, you may need to modify the indexing accordingly.
