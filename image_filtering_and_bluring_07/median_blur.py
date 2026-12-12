import cv2

'''
so median blur find the median from 3x3 matrix and put the value in the centre
syntax:
blurred=cv2.medianBlur(image,kernel_value) 

why the kernel value should be always on odd?
The main reason kernels are usually odd-sized is that an odd-sized matrix has one exact center pixel, whereas an even-sized matrix does not.
'''

image=cv2.imread('dog.webp')

blurred=cv2.medianBlur(image,7) 
cv2.imshow('original_image',image)
cv2.imshow('blurred_image',blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()