import cv2

'''
circle syntax

cv2.circle(image,center,radius,color,thickness)
'''
image=cv2.imread('dog.webp')

if image is None:
    print('image is not loaded error!')

else:
     center=(100,50)
     radius=40
     color=(255,0,0)#BGR ie pure blue
     thickness=-1

     cv2.circle(image,center,radius,color,thickness)
     cv2.imshow('line in an image',image)
     cv2.waitKey(0)
     cv2.destroyAllWindows()    