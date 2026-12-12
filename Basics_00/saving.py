import cv2


image= cv2.imread('day_1/dog.webp')


##to save the image

if image is not None:
    success=cv2.imwrite('saved_image.png',image)
    if success:
        print("image is successfully saved")
    else:
        print('failed to saved an image')
else:
    print("image couldnot load")