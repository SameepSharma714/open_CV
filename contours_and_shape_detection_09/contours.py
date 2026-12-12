'''
In simple words, contours help us identify the outer boundary of an object.

Why do we need contours?
Contours help us to:
- Detect objects in an image.
- Find the area of an object.
- Find the perimeter of an object.
- Identify different shapes.
- Count the number of objects.
syntax of countours:

contours, hierarchy = cv2.findContours(
    image,
    mode,
    method
)

Parameter	Meaning
image	Binary image
mode	Which contours to retrieve
method	How to approximate contour points




steps:
Original Image

Convert to Grayscale

Apply Thresholding

Find Contours

Draw Contours




cv2.drawContours() is an OpenCV function used to draw the detected boundaries (contours) of objects on an image.


cv2.drawContours(
    image,
    contours,
    contourIdx,
    color,
    thickness
)



Parameter	Meaning
image	    Image on which you want to draw contours
contours	List of detected contours
contourIdx	Which contour to draw

color	    Color of the contour
thickness	Thickness of the boundary line


Contour index	What it draws
0	First detected contour
1	Second detected contour
2	Third detected contour
3	Fourth detected contour
-1	All detected contours
'''



import cv2

img=cv2.imread('triangke.webp')
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

_,Thres=cv2.threshold(gray,200,255,cv2.THRESH_BINARY)



#find contours

contours, heiarchy=cv2.findContours(Thres,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(img,contours,-1,(0,255,0),3)

cv2.imshow('contours',img)
cv2.waitKey(0)
cv2.destroyAllWindows()