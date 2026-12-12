import cv2

face_cascade=cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
eye_cascade=cv2.CascadeClassifier('haarcascade_eye.xml')
smile_cascade=cv2.CascadeClassifier('haarcascade_smile.xml')
eyeglass_cascade=cv2.CascadeClassifier('haarcascade_eye_tree_eyeglasses.xml')



cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    face_s=face_cascade.detectMultiScale(gray,1.1,5)


    for(x,y,w,h) in face_s:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)


        roi_gray=gray[y:y+h,x:x+w]
        roi_color=frame[y:y+h,x:x+w]
        
        '''
        This is the interesting part.

You are extracting only the face area from the grayscale image.

y:y+h selects the rows (vertical portion).



x:x+w selects the columns (horizontal portion).

roi_color = frame[y:y+h, x:x+w]
This does exactly the same thing as the previous line, but from the original colored image.
        '''


        eyes=eye_cascade.detectMultiScale(roi_gray,1.1,10)

        if len(eyes)>0:
            cv2.putText(frame,"eyes_detected",(x,y-30),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,0,0),2)

        smiles=smile_cascade.detectMultiScale(roi_gray,1.7,20)
        if len(smiles)>0:
                        cv2.putText(frame,"smile_detected",(x,y+30),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,0,0),2)
        eye_glass=eye_cascade.detectMultiScale(roi_gray,1.7,20)
        if len(eye_glass)>0:
                                cv2.putText(frame,"Eye_glass_detected",(x,y+50),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,0,0),2)


    cv2.imshow('smart face detection',frame)

    if cv2.waitKey(1)& 0xFF==ord('q'):
            break
        
cap.release()
cv2.destroyAllWindows()

    