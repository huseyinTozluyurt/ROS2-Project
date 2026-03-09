#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class KonftelCameraNode(Node):
    def __init__(self):
        super().__init__('konftel_camera_node')

        self.bridge = CvBridge()
        self.publisher_ = self.create_publisher(Image, '/camera/image_raw', 10)

        self.cap = cv2.VideoCapture(2)   # Konftel Cam10 = /dev/video2

        if not self.cap.isOpened():
            self.get_logger().error('Could not open Konftel camera on /dev/video2')
            raise RuntimeError('Camera open failed')

        self.timer = self.create_timer(0.03, self.timer_callback)  # ~33 FPS
        self.get_logger().info('Konftel Camera Node has started.')

    def timer_callback(self):
        ret, frame = self.cap.read()

        if not ret:
            self.get_logger().warning('Failed to grab frame from camera.')
            return

        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        self.publisher_.publish(msg)

    def destroy_node(self):
        if hasattr(self, 'cap') and self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = KonftelCameraNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()