# ROS2 Camera Perception Pipeline

A ROS2 Jazzy project for camera-based perception using a Konftel Cam10 USB camera, OpenCV, and green object detection.

## Features

- Camera node for Konftel webcam
- Image processing node
- Bounding box visualization
- Green object detection node
- ROS2 topic-based modular architecture

## Topics

- `/camera/image_raw`
- `/camera/image_processed`
- `/camera/debug_image`
- `/camera/green_mask`
- `/camera/green_detected`

## Rqt Graph Showing ROS2 Nodes/Topics

<img width="1920" height="1080" alt="Screenshot from 2026-03-09 20-25-33" src="https://github.com/user-attachments/assets/c6cb6104-6521-4d5f-a998-5dccfd0bdfe6" />


## Real-Time Implementation of Robot Perception Pipeline

<img width="1920" height="1080" alt="Screenshot from 2026-03-09 20-20-49" src="https://github.com/user-attachments/assets/6dbf69fe-e777-4268-b7b3-e6f6ff595024" />
<img width="1920" height="1080" alt="Screenshot from 2026-03-09 20-20-40" src="https://github.com/user-attachments/assets/6f1f9994-da3e-4863-bc9c-4941bb8850f5" />
<img width="1920" height="1080" alt="Screenshot from 2026-03-09 20-20-32" src="https://github.com/user-attachments/assets/32f7ab87-bf7a-4b21-9950-2b838e1cd11e" />

## ROS Topic Lists
<img width="815" height="594" alt="Screenshot from 2026-03-09 18-58-08" src="https://github.com/user-attachments/assets/5d1617a6-e234-4ded-8040-ecb3727ea410" />


## Requirements

- Ubuntu 24.04
- ROS2 Jazzy
- Python 3
- OpenCV
- cv_bridge

## Build

```bash
cd ~/ros2_ws
colcon build --packages-select camera_perception_pipeline_ros2
source install/setup.bash

## Run

source ~/ros2_venv/bin/activate
export PYTHONNOUSERSITE=1
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch camera_perception_pipeline_ros2 camera_pipeline.launch.py

## Visualization

ros2 run rqt_image_view rqt_image_view

## Project Structure

camera_perception_pipeline_ros2/
├── launch/
├── resource/
├── camera_perception_pipeline_ros2/
│   ├── camera_node.py
│   ├── image_processor_node.py
│   ├── bounding_box_node.py
│   ├── green_object_detector_node.py
│   └── __init__.py
├── package.xml
├── setup.py
└── setup.cfg

---

