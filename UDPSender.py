import socket
import time
from xarm.wrapper import XArmAPI ## Will need to install the proper xArm SDK for this to work (maybe xarm-python-sdk)

# --- CONFIGURATION ---
ROBOT_IP = "192.168.1.196" # The IP of your physical xArm
UNITY_IP = "192.168.1.XXX" # The IP of your Unity PC or Magic Leap
PORT = 5005 

arm = XArmAPI(ROBOT_IP)
arm.motion_enable(enable=True)
arm.set_mode(0) #Sets to manual mode
arm.set_state(state=0)

# 2. Setup UDP Socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print(f"Streaming {ROBOT_IP} angles to {UNITY_IP}...")

try:
    while True:
        # Get actual joint angles from robot (returns list of 6 or 7)
        # there is also: code, angles = arm.get_servo_angle()
        angles = arm.angles 

        if angles:
            # Format: ["10.5", "20.1", "..."]
            message = ",".join(map(str, angles[:6]))
            
            sock.sendto(message.encode(), (UNITY_IP, PORT))
            
        time.sleep(0.01) # 100Hz streaming
except Exception as e:
    print(f"Error: {e}")
finally:
    arm.disconnect()
    sock.close()