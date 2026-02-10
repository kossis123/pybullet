#!/usr/bin/env python3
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
        self.scale=0.05
    def callback(self,msg:Joy):
            self.joints[1]=self.joints[1]+self.scale*msg.axes[0]
            self.joints[2]=self.joints[2]+self.scale*msg.axes[1]
            # self.joints[i]=self.joints[i]+self.scale*msg.buttons[i-1]
            self.joints[3]=self.joints[3]+(self.scale*msg.buttons[5])-(self.scale*msg.buttons[7])
            self.joints[4]=self.joints[4]+self.scale*msg.buttons[4]-self.scale*msg.buttons[6]    
            self.joints[3] = max(0.1, min(0.9, self.joints[3]))   # joint4
            self.joints[4] = max(-1.57, min(-0.5, self.joints[4]))  # joint5
            self.joints[5]=self.joints[5]+self.scale*msg.buttons[1]-self.scale*msg.buttons[3]
    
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