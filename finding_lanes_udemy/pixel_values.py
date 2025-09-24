import cv2

# Load the image using OpenCV
image = cv2.imread('bricks.png')
gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
# Get the dimensions of the image
height, width = gray.shape[:2]

# Iterate over each pixel
for y in range(height):
    for x in range(width):
        # Get the pixel value at (x, y)
        pixel = image[y, x]

        # Convert the pixel value to a string
        pixel_string = f'Pixel ({x}, {y}): {pixel}'

        # Display the pixel value on the image
        cv2.putText(image, pixel_string, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

# Display the image with pixel values
cv2.imshow('Image with Pixel Values', gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
