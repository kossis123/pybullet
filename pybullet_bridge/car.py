#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import pybullet as p
import pybullet_data
from std_msgs.msg import Float64MultiArray
class car(Node):
    def __init__(self):
        super().__init__("crc")
        self.sub=self.create_subscription(Float64MultiArray,"/track",self.callback,10)
        self.create_timer(1/240,self.load)
        p.connect(p.GUI)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        self.plane = p.loadURDF("plane.urdf")
        p.setGravity(0,0,-9.81)
        self.robot = p.loadURDF("/home/badassatron/ros2_ws/src/pybullet_bridge/urdf/newrobot.urdf",basePosition=[0,0,0.15], useFixedBase=False)
        self.numbers=p.getNumJoints(self.robot)
        self.joints=[0.0] * self.numbers
        print(len(self.joints))
        p.setTimeStep(1/240)
        
    def callback(self,msg):
        for i in range(min(len(msg.data),self.numbers)):
            self.joints[i]=msg.data[i]
    def load(self):
        for i,target in enumerate(self.joints):
            p.setJointMotorControl2(
                self.robot,
                i,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=target,
                force=150,
            )
            p.getJointInfo(self.robot, i)
        p.stepSimulation()
               
def main():
    rclpy.init()
    node=car()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == "__main__":
    main()