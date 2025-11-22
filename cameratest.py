import cv2
#let us access the cascade classifier
face_cascade = cv2.CascadeClassifier("C:/Users/KALLI SAI VISHNU/OneDrive/Desktop/filt/haarcascade_frontalface_alt.xml")
#first let us access the camera
cap = cv2.VideoCapture(0)
#now lets run the loop
while True:
    ret,frame = cap.read()
    #colorconversion
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    #detect the face in the frame
    faces = face_cascade.detectMultiScale(gray,scaleFactor = 1.1,
                                          minNeighbors=5)
    #let us draw the boundaries(rectangle)
    for(x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
    cv2.imshow('Webcam with the face detection',frame)
    if cv2.waitKey(1)& 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
