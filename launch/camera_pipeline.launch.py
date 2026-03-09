from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='camera_perception_pipeline_ros2',
            executable='camera_node',
            name='konftel_camera_node',
            output='screen'
        ),
        Node(
            package='camera_perception_pipeline_ros2',
            executable='image_processor_node',
            name='image_processor_node',
            output='screen'
        ),
        Node(
            package='camera_perception_pipeline_ros2',
            executable='bounding_box_node',
            name='bounding_box_node',
            output='screen'
        ),
        Node(
            package='camera_perception_pipeline_ros2',
            executable='green_object_detector_node',
            name='green_object_detector_node',
            output='screen'
        ),
    ])