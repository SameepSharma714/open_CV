import cv2

image=cv2.imread('dog.webp')

if image is not None:
                  #y-axis   x-axis cut
    cropped= image[100:200, 50:150]
    cv2.imshow('original image',image)
    cv2.imshow('cropped image',cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


else:
    print("image is not loaded")