#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class ImageProcessorNode(Node):
    def __init__(self):
        super().__init__('image_processor_node')

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        self.publisher_debug = self.create_publisher(
            Image,
            '/camera/image_processed',
            10
        )

        self.get_logger().info('Image Processor Node has started.')

    def image_callback(self, msg: Image):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        except Exception as e:
            self.get_logger().error(f'Failed to convert image: {e}')
            return

        blurred = cv2.GaussianBlur(frame, (5, 5), 0)

        debug_msg = self.bridge.cv2_to_imgmsg(blurred, encoding='bgr8')
        debug_msg.header = msg.header
        self.publisher_debug.publish(debug_msg)


def main(args=None):
    rclpy.init(args=args)
    node = ImageProcessorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()