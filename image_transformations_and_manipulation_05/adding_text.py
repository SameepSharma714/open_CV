import cv2

'''
put_text syntax
                     (x,y)
cv2.putText(image,text,org,font,fontscale,color,thickness)

fontscale=1.0 ie normal and 2.0=big
'''
image=cv2.imread('dog.webp')

if image is None:
    print('image is not loaded error!')

else:
     
     color=(255,0,0)#BGR ie pure blue
     thickness=2

     cv2.putText(image,'hello',(50,300),cv2.FONT_HERSHEY_SIMPLEX,1.2,color,thickness)
     cv2.imshow('line in an image',image)
     cv2.waitKey(0)
     cv2.destroyAllWindows()    