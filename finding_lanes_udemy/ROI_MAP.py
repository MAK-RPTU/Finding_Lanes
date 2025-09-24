import cv2
import matplotlib.pyplot as plt
import numpy as np
# Load the image
image = cv2.imread('bricks.png')
image_copy = image.copy()
# Define the ROI coordinates (left, top, width, height)
roi_points = np.array([[253, 117], [191, 569], [738, 550], [818, 156]], dtype=np.int32)
# roi_x = 100
# roi_y = 100
# roi_width = 300
# roi_height = 200
mask = np.zeros(image.shape[:2], dtype=np.uint8)
cv2.fillPoly(mask, [roi_points], 255)
roi = cv2.bitwise_and(image, image, mask=mask)
# Extract the ROI from the image
# roi = image[roi_y:roi_y+roi_height, roi_x:roi_x+roi_width]
non_zero_indices = np.where(mask != 0)
# Calculate the center of the ROI
# roi_center_x = roi_x + roi_width / 2
# roi_center_y = roi_y + roi_height / 2
x_values = non_zero_indices[1]
y_values = non_zero_indices[0]
# Calculate the scaling factors
# x_values = (x_values - np.mean(x_values)) / np.max(np.abs(x_values))
# y_values = (y_values - np.mean(y_values)) / np.max(np.abs(y_values))
# scale_x = 2.0 / roi_width
# scale_y = 2.0 / roi_height
centroid = np.mean(roi_points, axis=0)
print(centroid[0], centroid[1])
#scaled_values
x_scale_values = (x_values - centroid[0])/centroid[0]
y_scale_values = (centroid[1] - y_values)/centroid[1]


x_values_original = x_scale_values* (np.max(np.abs(x_values)) - np.min(np.abs(x_values))) + np.mean(x_values)
y_values_original = y_scale_values* (np.max(np.abs(y_values)) - np.min(np.abs(y_values))) + np.mean(y_values)

x_values_int = x_values_original.astype(int)
y_values_int = y_values_original.astype(int)

for x, y in zip(x_values_int, y_values_int):
    cv2.circle(image_copy, (x, y), 2, (255, 0, 0), -1)

plt.imshow(cv2.cvtColor(image_copy, cv2.COLOR_BGR2RGB))
plt.show()

print("Scaled x values:", x_values)
print("Scaled y values:", y_values)
print("Scaled x values:", x_scale_values)
print("max scaled x value: ", np.max(x_scale_values))
# np.set_printoptions(threshold=np.inf)
# for x in x_scale_values:
#     print(x_scale_values)
print("Scaled y values:", y_scale_values)
print("max scaled y value: ", np.max(y_scale_values))
# for y in y_scale_values:
#     print(y_scale_values)
# print("max x value: ", np.max(x_values))
# Iterate over the pixels in the ROI
# for y in range(roi_height):
#     for x in range(roi_width):
#         # Map the pixel coordinates to the normalized range [-1, 1]
#         normalized_x = (x - roi_center_x) * scale_x
#         normalized_y = (y - roi_center_y) * scale_y
#
#         # Do something with the normalized coordinates
#         # For example, draw a circle at each pixel
#         cv2.circle(roi, (x, y), 1, (255, 0, 0), -1)

# Show the modified ROI
# cv2.imshow('Modified ROI', roi)
# cv2.imshow('original', image)
cv2.imshow('ROI', roi)
# plt.imshow(image)
# plt.show()
plt.imshow(roi)
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()
