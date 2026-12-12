###.shape is used to define the dimension of the image. this attritubute give three things 
##height,width,channel
#here channel show color ie RGB. if image is gray sale then channel is not shown 

import cv2


image=cv2.imread('dog.webp')

if image is not None:
    h ,w,c=image.shape
    print(f'image loaded:\nHeight :{h}\nwidth: {w}\nchannel: {c}')

else:
    print('image could not load')