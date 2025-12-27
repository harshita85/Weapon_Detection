import numpy as np # it a python  labraries and it is used for mathematical or numeric calculation 
import cv2 #it is labraries and it stands for computer vision and it actualy works on opencv project
import imutils#easy resizing, rotations, etc.
import datetime#it is used for given date , given time etc

gun_cascade=cv2.CascadeClassifier(r'C:\Users\Hp\OneDrive\Desktop\python\Projects\cascade.xml')
#CascadeClassifier is used for classifying my cascade file.
camera=cv2.VideoCapture(0)# it gives the access to your camera.
#0 → use the default laptop webcam
#Creates a camera object to read video frames from

firstFrame= None
gun_exist=None
#this is a tow variable firstFrame varible and gun_exist varible ,both of set with none beacase as soon as any frame and any gun should capture this none replace with some values.

while True:

    ret, frame=camera.read()
    #ret → True if frame successfully read
    #frame → actual video frame (image)
    frame=imutils.resize(frame,width=500)
    #Reduces frame size
    #Makes processing faster and more efficient
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    #cascades work on black-and-white images,Also makes detection faster

    gun=gun_cascade.detectMultiScale(gray,1.3, 5,minSize=(100,100))
    #gray → input image
    #1.3 → scale factor (controls how fast the model shrinks the image to detect objects of different sizes)
    #5 → minimum neighbors (higher = fewer false positives)
    #minSize → ignore tiny objects
    
    if len(gun)>0:
        gun_exist=True
    for (x,y,w,h) in gun:
        frame =cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)
        #Draws a blue rectangle around weapon
        #(x, y) → top-left
        #(x+w, y+h) → bottom-right
        roi_gray=gray[y:y+h,x:x+w]
        roi_color=frame[y:y+h,x:x+w]
    if firstFrame is None:
        firstFrame=gray
        continue

    cv2.imshow("Security Feed",frame)
    #Displays a window showing camera output
    #With detection boxes drawn
    key=cv2.waitKey(1)& 0xFF

    if key==ord('q'):#Press q to stop camera and break loop
        break

if gun_exist:
    print("Guns Detected")
else:
    print("Guns didn't Detection!")

camera.release()
cv2.destroyAllWindows()#it is remove all the access frame after some point of time.