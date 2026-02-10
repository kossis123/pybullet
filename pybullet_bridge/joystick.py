import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from std_msgs.msg import Float64MultiArray
import pybullet as p
import pybullet_data
class joy(Node):
    def __init__(self):
        super().__init__("node_started")
        self.create_subscription(Joy,"/joy",self.callback,10)
        self.create_timer(1/240,self.load)
        p.connect(p.GUI)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        self.plane=p.loadURDF("plane.urdf")
        self.robot=p.loadURDF("/home/badassatron/ros2_ws/src/pybullet_bridge/urdf/gripper1.urdf", basePosition=[0,0,0.15],useFixedBase=False)
        p.setGravity(0,0,-9.81)
        self.numbers=p.getNumJoints(self.robot)
        self.joints=[0.0]*self.numbers
        self.scale=0.06
    def callback(self,msg:Joy):
        for i in range(1,min(len(msg.axes),self.numbers)):
            self.joints[i]=self.joints[i]+self.scale*msg.axes[i-1]
            # self.joints[i] = max(-1.5, min(1.5, self.joints[i]))
            
            
    def load(self):
        for i,target in enumerate(self.joints):
            p.setJointMotorControl2(
                self.robot,
                i,
                controlMode=p.POSITION_CONTROL,
                targetPosition=target

            )
        p.stepSimulation()
        

def main():
    rclpy.init()
    joystick=joy()
    rclpy.spin(joystick)
    rclpy.shutdown()
if __name__=="__main__":
    main()