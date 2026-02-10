#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import pybullet as p
from std_msgs.msg import Float64MultiArray
import pybullet_data
class run(Node):
    def __init__(self):
        
        super().__init__("koshish")
        self.sub=self.create_subscription(Float64MultiArray,"cmd",self.callback,10)
        p.connect(p.GUI)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setGravity(0,0,-9.81)
        self.robot=p.loadURDF("gripper1.urdf",useFixedBase=True)
        self.number=p.getNumJoints(self.robot)
        self.joints=[0.0]*self.number
        self.create_timer(1/240,self.load)
        p.setTimeStep(1/240)
    def load(self):
        for i,target in enumerate(self.joints):
            p.setJointMotorControl2(
                bodyUniqueId=self.robot,
                jointIndex=i,
                controlMode=p.POSITION_CONTROL,
                targetPosition=target   



            )
        p.stepSimulation()
    def callback(self,msg):
        for i in range (min(len(msg.data),self.number)):
            self.joints[i]=msg.data[i]
def main():
    rclpy.init()
    let=run()
    rclpy.spin(let)
    rclpy.shutdown()
if __name__=="__main__":
    main()


