##Amanjot B
##Live Facial Recognition Pipeline with DeepFace
##Remember to upload a picture of yourself into your folder and then it will recognize your live face always with the reference image.

import threading

import cv2
from deepface import DeepFace

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) ##if you only have one caemera, zero

cap.set(cv2.CAP_PROP_FRAME_WIDTH,640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT,480)

counter = 0 ##when we have certain amount, check the counter

face_match = False ##if there is a match or not

#reference_img = cv2.imread("reference.jpg") ##load the reference image
reference_img = cv2.imread("C:\\Users\\amanj\\OneDrive\\Desktop\\Coding\\Portfolio\\reference.jpg")

def check_face(frame): ##frame parameter
  global face_match ##global object: only referenced inside a function
  try:
    if DeepFace.verify (frame, reference_img.copy())['verified']:
        ##object being the same, verifying. Boolean
        face_match=True
    else:
        face_match=False
  except ValueError: ##if somehow nothing works
        face_match=False
 
while True: 

 ret, frame = cap.read() ##returns two values

 if ret: ##if there is a return value
    if counter % 38 == 8: ##every 30 iterations, start new thread

        try: ##compares image on camera with reference
            threading. Thread(target=check_face, args=(frame.copy(),)).start() 
            ##check if face is target
        except ValueError: ##if nothing works then valueerror
            pass
    counter += 1

    if face_match: ##if there is a face macth, put a text on image
        cv2.putText(frame, "Amanjot Banga", (20, 450), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
        ##the text is MATCH when same as reference. green value colour
    else:
        cv2.putText(frame, "Amanjot Banga", (20, 450), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)
        ##the text is NO MATCH when not same as reference. red value colour

    cv2.imshow("video", frame) ##show the results each time

 key = cv2.waitKey(1) ##if this key 'q' then break the loop
 if key == ord("q"):
    break
 
cv2.destroyAllWindows() #close

##install opencv-python deepface












