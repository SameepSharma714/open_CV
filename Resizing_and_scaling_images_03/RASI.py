""""
Syntax for resizing
cv2.resize(src ,dsize ,fx ,fy ,interpolation)
            (width,height)
src=original image
dsize=dimension of image ie resizing dimension of our need . At first width then height for resize of image
"""


import cv2

image=cv2.imread('dog.webp')

if image is not None:
    print('image is loaded')
    resize=cv2.resize(image,(300,300))
    cv2.imshow('original image',image)
    cv2.imshow('resized image',resize)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


else:
    print('image is not loaded')
