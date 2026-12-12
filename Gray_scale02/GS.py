import cv2


image= cv2.imread('dog.webp')

if image is not None:
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("gray image",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print('the image is not loaded')