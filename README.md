# AMR Simulation – ROS 2 Humble

This package simulates a differential-drive Autonomous Mobile Robot (AMR) using ROS 2 Humble. It includes a URDF/XACRO model, TF2 broadcasting, and a Python node that simulates motion via `/cmd_vel`. The robot is visualized in RViz2.

---

## Features

* Parameterized XACRO model with:

  * `base_link`, `left_wheel`, `right_wheel`
  * Optional `lidar_link` for bonus
* TF2 frame tree: `base_link → wheels`, `lidar_link`
* Motion controller node (`amr_controller.py`) simulating square movement
* RViz2 visualization with:

  * Robot model
  * TF tree
  * LaserScan display via `fake_laser.py`

---

## Package Structure

```
amr_sim/
├── urdf/amr.urdf.xacro
├── launch/display.launch.py
├── scripts/
│   ├── amr_controller.py
│   └── fake_laser.py         
├── rviz/amr_config.rviz      
├── package.xml
├── setup.py
└── README.md
```

---

##  Setup & Build

```bash
# Install colcon if not already installed
sudo apt install python3-colcon-common-extensions

# Navigate to your workspace
cd ~/ros2_ws

# Source ROS 2 Humble
source /opt/ros/humble/setup.bash

# Build only this package
colcon build --packages-select amr_sim

# Source the workspace overlay
source install/setup.bash
```

---

## Launch the Simulation

```bash
ros2 launch amr_sim display.launch.py
```

This will:

* Start `robot_state_publisher`
* Start `amr_controller.py` (publishing velocity commands on `/cmd_vel`)
* Launch RViz2 with the robot model and TF tree
* Run `fake_laser.py` for bonus visualization on `/scan`

---

## Notes

* The robot does **not physically move in RViz2** (no physics simulation)
* Motion is simulated logically via velocity commands

---

## Screenshots and video

<img width="1220" height="855" alt="Screenshot from 2025-08-03 05-26-49" src="https://github.com/user-attachments/assets/08c3be6b-0584-42b1-b526-cb07da51656a" />
[Screencast from 08-03-2025 05:26:56 AM.webm](https://github.com/user-attachments/assets/b475a643-1838-41f3-8b8f-f5768e512b5b)
<img width="1220" height="855" alt="Screenshot from 2025-08-03 05-26-37" src="https://github.com/user-attachments/assets/d6b5dcb6-a54d-4b2b-9e3e-966c85baab74" />



---



Maintainer: Mohammed Naveedh M
