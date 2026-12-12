import cv2

'''
gaussian blur syntax
blurred=cv2.GaussianBlur(image,(kernel_size_x,kernel_size_y),sigma)
kernel x and y should be in odd number
sigma=for strong blur if 0 then open cv decide itselt how much blur the image should be .

kernel=so considering for blur if there is a 3x3 image then we calculate the average of all the pixels and put the result in the center which result in as a blured image

why the kernel value should be always on odd?
The main reason kernels are usually odd-sized is that an odd-sized matrix has one exact center pixel, whereas an even-sized matrix does not.


'''

image=cv2.imread('dog.webp')

blurred=cv2.GaussianBlur(image,(7,7),0) 

cv2.imshow('original_image',image)
cv2.imshow('blurred_image',blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()