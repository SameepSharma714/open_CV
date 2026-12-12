'''
there are three levels for this

level1:
1:open the camera ie videocapture(0)
2:the camera will save the images for this we use videowriter()
3:to stop the camera we use release()

level2:
1:open the webcam
2:to know the height and width of the camera
3:to start the record and save the file
4:show the saved frames
5:if user pressed q then he/she needs to quit

videowriter function= helps to save the video in the computer
syntax=cv2.VideoWriter(filename,codec,fps,frame_size)

codec=compression format
framesize=width and height
'''


import cv2


camera=cv2.VideoCapture(0)

##asking the width and height of the camera from the camera
frame_width=int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height=int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))


codec=cv2.VideoWriter_fourcc(*'XVID')
recorder=cv2.VideoWriter('my_video_avi',codec,20,(frame_width,frame_height))



while True:
    success,image=camera.read()

    if not success:
        break

    recorder.write(image)
    cv2.imshow('Recording Live',image)


    if cv2.waitKey(1) & 0xFF==ord('q'):
        break


camera.release()
recorder.release()
cv2.destroyAllWindows()