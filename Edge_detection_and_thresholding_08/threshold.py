'''
Thresholding is the process of converting an image into different intensity regions by comparing each pixel value against a predefined threshold.

In simple words, it separates pixels based on their intensity.

255 if I(x,y)>127
0 if I(x,y)<=127

Let's understand with pixel values:
Original pixel	Output pixel
20	0 (Black)
70	0 (Black)
120	0 (Black)
150	255 (White)
200	255 (White)
240	255 (White)



syntax:
ret, thresh = cv2.threshold(
    src,
    thresh,
    maxval,
    type
)

'''


import cv2

image=cv2.imread('open.webp',cv2.IMREAD_GRAYSCALE)
ret,thres=cv2.threshold(image,120,255,cv2.THRESH_BINARY)





cv2.imshow("og image",image)
cv2.imshow('after image',thres)
cv2.waitKey(0)
cv2.destroyAllWindows()