from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'camera_perception_pipeline_ros2'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='huseyin',
    maintainer_email='huseyin@todo.todo',
    description='ROS2 camera perception pipeline using USB camera, OpenCV processing, and bounding box detection.',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'camera_node = camera_perception_pipeline_ros2.camera_node:main',
            'image_processor_node = camera_perception_pipeline_ros2.image_processor_node:main',
            'bounding_box_node = camera_perception_pipeline_ros2.bounding_box_node:main',
            'green_object_detector_node = camera_perception_pipeline_ros2.green_object_detector_node:main',
        ],
    },
)