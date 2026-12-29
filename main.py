from negotiate_5v_5a import negotiate_5v_5a

negotiate_5v_5a()

from core.detector import BirdDetector
from core.tracker import Tracker
from core.camera import Camera
#from core.test_cam import Camera
from core.visuals import Visuals
from core.servo import Servo
from core.hardware_manager import Hardware
from core.water import Water


import cv2
import time

# frame = cv2.imread("test.png")

water = Water()
camera = Camera()
detector = BirdDetector()
tracker = Tracker()
visuals = Visuals()
servo = Servo()
hardware = Hardware()

frame_count = 0

while True:
    #hardware.reset_servos()  # Reset servos to default positions at the start of each loop iteration
    #time.sleep(50)

    frame = camera.get_frame()

    if frame is None:
        break

    frame = cv2.resize(frame, (detector.resolution["x"], detector.resolution["y"]))
    
    frame_size = detector.resolution

    if frame_count % 15 == 0:
        birds = detector.detect(frame)

    best_bird = tracker.track(birds, frame_size)
    
    visuals.draw_birds(frame, birds)
    visuals.draw_target(frame, best_bird)
    visuals.draw_center(frame, frame_size)
    
    if best_bird:
        angles = servo.calculateAngles(detector.resolution["x"], detector.resolution["y"], best_bird)
        hardware.move_servo("pan", angles["pan"])
        hardware.move_servo("tilt", angles["tilt"])
        water.shoot()
        print(best_bird, "", frame_count)
        print(angles)
        best_bird = None
        #break
        
    frame_count += 1

camera.release()