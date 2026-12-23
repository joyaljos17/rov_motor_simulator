# ROS 2 Motor RPM Simulator for Underwater Robotics

## Project Overview

This project implements a ROS 2-based motor controller simulator that receives velocity commands, converts them into individual motor RPM values, simulates motor response behavior, and publishes real-time RPM telemetry.

The project demonstrates basic motor control logic and ROS 2 communication for underwater robotics applications.

## Features

- Subscribes to velocity commands using `/cmd_vel`.
- Converts linear and angular velocity into left and right motor RPM.
- Simulates gradual motor acceleration and deceleration.
- Publishes motor RPM telemetry at 10 Hz.
- Supports forward, reverse, stop, and turning movements.

## System Architecture

```text
       Velocity Command
           /cmd_vel
              |
              v
      Motor Controller
              |
              v
       RPM Calculation
              |
              v
      Motor Response
        Simulation
          /     \
         v       v
    Left Motor  Right Motor
       RPM         RPM
         |          |
         v          v
 /left_motor/rpm  /right_motor/rpm
```

## Robot Parameters

| Parameter | Value |
|---|---:|
| Wheel radius | 0.1 m |
| Wheel base | 0.4 m |
| Simulation frequency | 10 Hz |
| RPM change per update | 5 RPM |

## RPM Calculation

The differential-drive equations are:

**Left wheel velocity:**

`V_left = linear_velocity - (angular_velocity * wheel_base / 2)`

**Right wheel velocity:**

`V_right = linear_velocity + (angular_velocity * wheel_base / 2)`

Wheel velocity is converted into RPM using:

`RPM = (wheel_velocity / (2 * pi * wheel_radius)) * 60`

## Motor Response Simulation

The simulator does not instantly change the motor RPM.

Instead, it gradually moves the current RPM towards the target RPM in increments of 5 RPM per update.

A ROS 2 timer executes the simulation at 10 Hz (every 0.1 seconds).

## ROS 2 Topics

| Topic | Message Type | Purpose |
|---|---|---|
| `/cmd_vel` | geometry_msgs/msg/Twist | Velocity command input |
| `/left_motor/rpm` | std_msgs/msg/Float32 | Left motor RPM telemetry |
| `/right_motor/rpm` | std_msgs/msg/Float32 | Right motor RPM telemetry |

## Requirements

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- colcon build tools

## Installation and Build

Clone the repository into your ROS 2 workspace:

```bash
cd ~/ros2_ws/src
git clone https://github.com/joyaljos17/rov_motor_simulator.git
```

Build the package:

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select rov_motor_simulator
source install/setup.bash
```

## Run the Simulator

```bash
ros2 run rov_motor_simulator motor_controller
```

## Testing

### Forward Movement

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular: {z: 0.0}}"
```

Expected target: Both motors approximately +95.49 RPM.

### Reverse Movement

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: -1.0}, angular: {z: 0.0}}"
```

Expected target: Both motors approximately -95.49 RPM.

### Turning Movement

#### Left Turn

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 1.0}}"
```

Expected target:
- Left motor: approximately -19.10 RPM
- Right motor: approximately +19.10 RPM

#### Right Turn

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: -1.0}}"
```

Expected target:
- Left motor: approximately +19.10 RPM
- Right motor: approximately -19.10 RPM

### Stop

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 0.0}}"
```

Expected target: Both motors 0 RPM.

### Monitor Motor Telemetry

```bash
ros2 topic echo /left_motor/rpm
```

```bash
ros2 topic echo /right_motor/rpm
```

## Validation Results

The motor simulator was tested using ROS 2 command-line tools.

| Test | Expected Result | Status |
|---|---|---|
| Forward | Both motors +95.49 RPM | Passed |
| Reverse | Both motors -95.49 RPM | Passed |
| Left Turn | Left -19.10, Right +19.10 RPM | Passed |
| Right Turn | Left +19.10, Right -19.10 RPM | Passed |
| Stop | Both motors 0 RPM | Passed |

All functional tests were completed successfully.

## Screenshots

Screenshots demonstrating the ROS 2 motor simulator and its functional tests are available in the `screenshots/` directory.

## Screenshots

### 1. ROS 2 Node Running
![Node Running](screenshots/01_node_running.png)

### 2. ROS 2 Topics
![ROS 2 Topics](screenshots/02_ros_topics.png)

### 3. Motor Movement Tests
![Motor Movement Tests](screenshots/03_all_movement_tests.png)

## Technologies Used

- ROS 2 Jazzy
- Python
- rclpy
- geometry_msgs
- std_msgs
- Ubuntu 24.04
