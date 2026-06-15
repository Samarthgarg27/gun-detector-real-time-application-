import cv2
a=cv2.CascadeClassifier("cascade.xml")
b=cv2.VideoCapture(0)
while True:
    c_rec,d_image=b.read()
    e=cv2.cvtColor(d_image, cv2.COLOR_BGR2GRAY)
    f=cascade
