import cv2


'''
    rectangle syntax
    cv2.line(image,pt1,pt2,color,thickness)
    pt1=top_left corner point 
    pt2=bottom_right corner point
     
    '''

image=cv2.imread('dog.webp')

if image is None:
    print('image is not loaded error!!')


      

else:
     pt1=(50,100)
     pt2=(300,400)
     color=(255,0,0)#BGR ie pure blue
     thickness=5

     cv2.rectangle(image,pt1,pt2,color,thickness)
     cv2.imshow('line in an image',image)
     cv2.waitKey(0)
     cv2.destroyAllWindows()    

