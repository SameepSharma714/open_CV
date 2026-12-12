import cv2

image=cv2.imread('dog.webp')

'''
    syntax
    cv2.flip(original_image,flipcode())
    flipcode has three number:
    0=flip vertically ie top to bottom
    1=flip horizontally ie left to right
    -1=this means 0 and 1 both
    '''

if image is None:
    print("image is not loaded error!")


else:
  flipped_image= cv2.flip(image,flipCode=-1)
  cv2.imshow('this is the flipped_image',flipped_image)
  cv2.waitKey(0)
  cv2.destroyAllWindows()