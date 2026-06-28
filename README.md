# Restaurant Butler Robot (ROS 2)

## Overview

Restaurant Butler is a ROS 2 Jazzy based mobile service robot simulation developed as part of the **Goat Robotics – Robotics Engineer Internship Assessment**.

The project demonstrates a modular software architecture for a restaurant service robot operating inside a Gazebo simulation environment. The system includes robot simulation, order management, navigation architecture, state management, and motion execution.

---

## Features

* ROS 2 Jazzy
* Gazebo Harmonic Simulation
* Differential Drive Mobile Robot
* Custom Restaurant World
* Robot State Machine
* Order Management System
* Navigation Manager
* Waypoint Manager
* Motion Executor
* Confirmation Manager
* Cancel Manager
* Modular Python Architecture

---

## Project Structure

```
restaurant_butler/
├── config/
├── launch/
├── models/
├── resource/
├── restaurant_butler/
├── rviz/
├── urdf/
├── worlds/
├── package.xml
├── setup.py
└── README.md
```

---

## Software Architecture

```
Restaurant Butler
        │
        ▼
 Order Manager
        │
        ▼
 Robot State Machine
        │
        ▼
 Navigator
        │
        ▼
 Waypoint Manager
        │
        ▼
 Motion Executor
        │
        ▼
 Diff Drive Controller
        │
        ▼
 Gazebo Simulation
```

---

## Build

```bash
cd ~/goat_robotics_ws

source /opt/ros/jazzy/setup.bash

colcon build --packages-select restaurant_butler

source install/setup.bash
```

---

## Launch Simulation

```bash
ros2 launch restaurant_butler simulation.launch.py
```

---

## Run Restaurant Butler

```bash
ros2 run restaurant_butler main
```

---

## Technologies Used

* ROS 2 Jazzy
* Gazebo Harmonic
* Python
* Xacro
* ros2_control
* Git
* Ubuntu 24.04

---

## Current Implementation

Implemented:

* Robot Simulation
* Restaurant World
* Robot Description (URDF/Xacro)
* ros2_control Integration
* Motion Executor
* Robot State Machine
* Order Manager
* Navigation Architecture
* Waypoint Manager
* Confirmation Manager
* Cancel Manager

Future Improvements:

* Nav2 Integration
* SLAM Mapping
* Autonomous Navigation
* Dynamic Obstacle Avoidance
* Multi-table Mission Planning

---

## Repository

This repository was developed for the Goat Robotics Robotics Engineer Internship Assessment.

---

## Author

**Aadhithya Ravi**

B.E. Mechatronics Engineering

Robotics | ROS 2 | Automation | Embedded Systems
