# Quadruped Robot Simulation with LiDAR Obstacle Avoidance

A ROS 2 and Gazebo simulation of a four-legged robot that reacts to obstacles using a LiDAR.

## What is included
- `urdf/quadruped.urdf.xacro`: robot model with 12 revolute leg joints and a 360 degree LiDAR
- `worlds/obstacle_room.sdf`: test world
- `scripts/obstacle_avoidance.py`: reads `/scan`; moves forward when clear, turns toward the more open side when an obstacle is within 0.7 m

## Current limitation
The robot does not walk yet. The script moves the whole model using Gazebo's set_pose service.

## Next step
Add joint controllers and a walking gait.
