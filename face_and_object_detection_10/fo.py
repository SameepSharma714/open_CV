import cv2

face_cascade = cv2.CascadeClassifier(
    'haarcascade_frontalface_default.xml'
)

cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()

    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    face_s=face_cascade.detectMultiScale(gray,1.1,5)



    '''
detectMultiScale() is a method of OpenCV's CascadeClassifier. It is used to detect objects of different sizes in an image, such as faces, eyes, smiles, and pedestrians.   

syntax:
objects = cascade.detectMultiScale(
    image,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30),
    maxSize=(300, 300)
)

Parameter	Main purpose
image	         Input grayscale image
scaleFactor	    Controls scale changes
minNeighbors	Controls detection acceptance
minSize	Minimum  detection size
maxSize	Maximum  detection size

What does it return?
detectMultiScale() returns a list of rectangles in this format:
(x, y, width, height)

    '''

    for(x,y,w,h) in face_s:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

        
        '''
        Parameter	Meaning
img	Original image on which rectangle is drawn
(x, y)	Top-left corner of rectangle
(x+w, y+h)	Bottom-right corner of rectangle
(0, 255, 0)	Green color in BGR format
2	Thickness of rectangle border in pixels

In OpenCV, x, y, w, h represent the position and size of a detected object (face).
- x = X-coordinate (horizontal position of the top-left corner).
- y = Y-coordinate (vertical position of the top-left corner).
- w = Width of the rectangle.
- h = Height of the rectangle.
        '''


    cv2.imshow("webcam_detection",frame)

    if cv2.waitKey(1)& 0xFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()


    