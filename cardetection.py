import cv2
import imutils


print("Loading  the algorithm.....")
alg = 'cars.xml'
loaded_alg = cv2.CascadeClassifier(alg)
print("Algorithm loaded..")

print("Initializing the camera....")
cam = cv2.VideoCapture(0)
count = 1

while  True :
    _,img = cam.read()
    img = imutils.resize(img,width=1000)
    grayImg = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    
    cars = loaded_alg.detectMultiScale(grayImg,1.1,2)
    
    for (x,y,w,h) in cars :
        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
        
    
    b = str(len(cars))
    n = int(b)
    
    cv2.imshow("Car detector",img)
    print("---------------------------------------------")
    print("South : %d"%n)
    
    if n >= 10 :
        print("More traffic detected on south !!!!,  turn on the redlight....")
    else:
        print("No traffic in south.......")
        
    key = cv2.waitKey(20)
    if key == 27 :
        break
cam.release()
cv2.destroyAllWindows()