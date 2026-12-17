<div align="center">

# 🤖 Quadruped Obstacle Avoidance

**A four-legged robot that senses obstacles with LiDAR and steers around them in simulation**

![ROS 2](https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white)
![Gazebo](https://img.shields.io/badge/Gazebo-F58113?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

</div>

---

## ✨ Features
- 🦿 URDF/Xacro model with 12 revolute leg joints
- 📡 Simulated 360° LiDAR
- 🧠 Python node that avoids obstacles
- 🧱 Custom obstacle room world

## 🔄 How it works

```mermaid
flowchart LR
    A[LiDAR scan] --> B{Obstacle within 0.7 m?}
    B -- Yes --> C[Turn to the more open side]
    B -- No --> D[Move forward]
```

## 📁 Project structure

| Path | Contents |
|---|---|
| `urdf/` | Robot model |
| `worlds/` | Simulation world |
| `scripts/` | Obstacle avoidance node |

## 🚧 Current limitation
The legs do not walk yet. The script moves the whole model using Gazebo's `set_pose` service.

## 🎯 Next steps
- [ ] Add joint controllers
- [ ] Build a walking gait
- [ ] Add a launch file

---

<div align="center">

Made by **Sayali Katkar** · [LinkedIn](https://www.linkedin.com/in/sayali-katkar-376734329)

</div>
