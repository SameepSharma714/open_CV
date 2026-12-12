'''
sharpening filter explain
Sharpening Filter in OpenCV
A sharpening filter is an image filtering technique used to make an image look clearer by enhancing its edges and fine details.

In simple words:

Blur filter makes an image smoother.

Sharpening filter makes an image details and edges more prominent.

1. How does sharpening work?
Sharpening works by emphasizing the difference between a pixel and its neighboring pixels.

Unlike an averaging filter, which reduces differences between neighboring pixels, a sharpening filter increases those differences.

sharpening syntax:
cv2.filter2D(src,sdepth,ddepth)

Parameter	Meaning
src	Input image
ddepth	Output image depth (-1 means same depth as input)
kernel	Filtering matrix


'''

import cv2
import numpy as np

image=cv2.imread('dog.webp')

sharpen_kernel=np.array([
    [0,-1,0],
    [-1,5,-1],
    [0,-1,0]
])


sharpened=cv2.filter2D(image,-1,sharpen_kernel)

cv2.imshow('original image',image)
cv2.imshow('sharpened image',sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()