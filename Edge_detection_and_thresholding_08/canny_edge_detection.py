'''
Canny Edge Detection in OpenCV
Canny Edge Detection is an edge detection algorithm used in image processing to identify the boundaries of objects in an image.

For example, suppose you have an image of a car. Canny detects the edges separating the car from its background, including its windows, wheels, and outer body.

syntax:
cv2.Canny(image, threshold1, threshold2)



'''

import cv2

image=cv2.imread('dog.webp',cv2.IMREAD_GRAYSCALE)

edges=cv2.Canny(image,50,150)
'''
- Gradient below 50 → non-edge.
- Gradient above 150 → strong edge.
- Gradient between 50 and 150 → weak edge, checked using hysteresis.
These thresholds are applied after non-maximum suppression.




only the pixels which has value in between 100 to 200 or higher than 200 is considered has edege
Yes! Exactly. With cv2.Canny(img, 100, 200):

Below 100: Not considered an edge (discarded).

Between 100 and 200: Considered a weak edge.

Above 200: Considered a strong edge.

But there is one important condition:

Strong edges (above 200) are always retained.

Weak edges (100–200) are retained only if connected to a strong edge.

Weak edges without a connection to a strong edge are discarded.



'''

cv2.imshow("og image",image)
cv2.imshow('after image',edges)
cv2.waitKey(0)
cv2.destroyAllWindows()