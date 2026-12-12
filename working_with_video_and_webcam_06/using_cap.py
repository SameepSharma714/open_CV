import cv2

cap=cv2.VideoCapture(0)##0 if using the internal camera which is in the laptop .1 if using a external camera ie webcam

while True:
    ret,frame=cap.read() #ret means return true or false if image runs or not and frame = returns an image ie video

    if not ret:
        print('could not read frame')
        break

    cv2.imshow('webcam feed',frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):##ord gives the ascii value of any alpabets
        print('quitting')
        break

cap.release()##if q is pressed .release turn off the camera
cv2.destroyAllWindows()

