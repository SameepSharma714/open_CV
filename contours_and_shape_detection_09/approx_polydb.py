'''
Suppose OpenCV detects the boundary of an object. That boundary may contain hundreds of points.

approxPolyDP() reduces unnecessary points and represents the boundary using fewer points.


approx = cv2.approxPolyDP(
    curve,
    epsilon,
    closed
)
Parameter	Meaning
curve	Original contour
epsilon	Maximum approximation accuracy (distance tolerance)
closed	Whether the contour is closed

Understanding epsilon
epsilon controls how much detail is removed.
- Small epsilon → More points retained → More accurate boundary.
- Large epsilon → Fewer points retained → More simplified boundary.


steps for shape detection
Original Image

Grayscale + Thresholding

findContours()

approxPolyDP()

Reduces unnecessary contour points

Count vertices and identify shape

'''



import cv2
import numpy as np

img = cv2.imread('triangke.webp')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

_, Thres = cv2.threshold(
    gray, 200, 255, cv2.THRESH_BINARY_INV
)

# Find contours
contours, hierarchy = cv2.findContours(
    Thres,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

for contour in contours:

    # Approximate contour
    epsilon = 0.01 * cv2.arcLength(contour, True)

    approx = cv2.approxPolyDP(
        contour,
        epsilon,
        True
    )

    corners = len(approx)

    # Identify shape
    if corners == 3:
        shape_name = "Triangle"

    elif corners == 4:
        shape_name = "Rectangle"

    elif corners == 5:
        shape_name = "Pentagon"

    elif corners > 5:
        shape_name = "Circle"

    else:
        shape_name = "Unknown"

    # Draw approximated contour
    cv2.drawContours(img, [approx], -1, (0, 255, 0), 2)

    # Get starting coordinates
    x = approx.ravel()[0]
    y = approx.ravel()[1] +10

    # Display shape name
    cv2.putText(
        img,
        shape_name,
        (x, y),
        cv2.FONT_HERSHEY_COMPLEX,
        0.6,
        (255, 0, 0),
        2
    )

cv2.imshow('contours', img)

cv2.waitKey(0)
cv2.destroyAllWindows()
