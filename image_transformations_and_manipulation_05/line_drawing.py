import cv2
image=cv2.imread('dog.webp')

'''
    line syntax
    cv2.line(image,pt1,pt2,color,thickness)
    '''

if image is None:
    print('image is not loaded error!')

else:
     pt1=(50,100)
     pt2=(300,100)
     color=(255,0,0)#BGR ie pure blue
     thickness=5

     cv2.line(image,pt1,pt2,color,thickness)
     cv2.imshow('line in an image',image)
     cv2.waitKey(0)
     cv2.destroyAllWindows()    