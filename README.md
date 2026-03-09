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

