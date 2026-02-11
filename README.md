# PyBullet ROS 2 Bridge

This repository contains a **ROS 2 package** to simulate and control a robot URDF in **PyBullet** .
(Joystick feature for gripper1 urdf)
(contains 2 different urdf that can be controlled through ros nodes)
## Features

- Load robot URDF in PyBullet
- Control robot joints using a joystick
- Demonstrates real-time ROS 2 <-> PyBullet integration
- Easy to extend for other robots or controllers

## Requirements

- ROS 2 Humble/Foxy/Galactic (depending on your setup)
- Python 3
- PyBullet
- ROS 2 `joy` package (for joystick integration)

## Installation

1. Clone this repository into your ROS 2 workspace:

```bash
cd ~/ros2_ws/src
git clone https://github.com/kossis123/pybullet_bridge.git
