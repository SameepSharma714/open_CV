import cv2


image= cv2.imread('dog.webp')


# if image is None:
#     print('image is not found')
# else:
#     print('image is loaded successfully')

if image is not None:
    cv2.imshow('image showing',image)##used to show the or display the image
    cv2.waitKey(0)         ##pause the window to look the image by the user and 0 means the window is paused until any key is pressed
    cv2.destroyAllWindows()###it is used to close the window or image successfully
else:
    print('couldnot load the image')