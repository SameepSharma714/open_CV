'''
Bitwise Operations in OpenCV
Bitwise operations are operations performed on individual bits of pixel values. In OpenCV, they are commonly used to combine images, extract specific regions, and create masks.

Let's understand them mathematically and practically.
1. What are bitwise operations?
Computers represent pixel values in binary (0s and 1s).

For example, suppose we have two 8-bit pixel values:
\[
A=10=00001010
\]

\[
B=12=00001100
\]

We can perform operations on their individual bits.  




and_img = cv2.bitwise_and(img1, img2)
or_img = cv2.bitwise_or(img1, img2)
not_img = cv2.bitwise_not(img1)
xor_img = cv2.bitwise_xor(img1, img2)


1. Bitwise AND
Simple meaning: Keeps only the common parts (where both images have 1).

2. Bitwise OR
Simple meaning: Combines both images. If either image has 1, the result is 1.


3. Bitwise NOT
Simple meaning: Reverses the image's bits (0 becomes 1 and 1 becomes 0).



4. Bitwise XOR
Simple meaning: Keeps only the parts where two images have different bits.


'''

import cv2
import numpy as np

img1= np.zeros((300,300), dtype='uint8') 
img2= np.zeros((300,300), dtype='uint8') 

cv2.circle(img1,(150,150),100,255,-1)

cv2.rectangle(img2,(110,110),(260,260),255,-1)


bitwise_and=cv2.bitwise_and(img1,img2)
bitwise_or=cv2.bitwise_or(img1,img2)
bitwise_not=cv2.bitwise_not(img1)


cv2.imshow('circle',img1)
cv2.imshow('rectangle',img2)
cv2.imshow('AND',bitwise_and)
cv2.imshow('or',bitwise_or)
cv2.imshow('Not',bitwise_not)

cv2.waitKey(0)
cv2.destroyAllWindows()