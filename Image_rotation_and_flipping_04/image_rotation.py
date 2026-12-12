"""
syntax:cv2.getRotationMatrix2D(center, angle, scale)

center = w//2 and h//2 


"""


import cv2

image=cv2.imread('dog.webp')

if image is not None:
  (h,w)= image.shape[:2]


  center=(w//2, h//2)
  M=cv2.getRotationMatrix2D(center,90,1.0)
  rotated=cv2.warpAffine(image,M,(w,h))
  #syntax cv2.warpAffine(src, M, dsize)
##cv2.warpAffine() is an OpenCV function used to apply an affine transformation to an image.
# In simple words, it changes the position, orientation, or shape of an image based on a transformation matrix.
  cv2.imshow('original image',image)
  cv2.imshow('rotated image',rotated)
  cv2.waitKey(0)
  cv2.destroyAllWindows()


else:
  print('image is not loaded')