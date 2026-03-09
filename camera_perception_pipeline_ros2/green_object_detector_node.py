#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np


class GreenObjectDetectorNode(Node):
    def __init__(self):
        super().__init__('green_object_detector_node')

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        self.mask_publisher = self.create_publisher(
            Image,
            '/camera/green_mask',
            10
        )

        self.detected_publisher = self.create_publisher(
            Image,
            '/camera/green_detected',
            10
        )

        self.get_logger().info('Green Object Detector Node has started.')

    def image_callback(self, msg: Image):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        except Exception as e:
            self.get_logger().error(f'Failed to convert image: {e}')
            return

        output = frame.copy()

        # Convert BGR image to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Green range in HSV
        lower_green = np.array([35, 40, 40])
        upper_green = np.array([85, 255, 255])

        # Create green mask
        mask = cv2.inRange(hsv, lower_green, upper_green)

        # Morphological cleaning
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

        # Optional blur
        mask = cv2.GaussianBlur(mask, (5, 5), 0)

        # Find contours
        contours, _ = cv2.findContours(
            mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        largest_area = 0
        largest_box = None

        for cnt in contours:
            area = cv2.contourArea(cnt)

            if area > 2000:
                x, y, w, h = cv2.boundingRect(cnt)

                if area > largest_area:
                    largest_area = area
                    largest_box = (x, y, w, h)

                # Draw rectangle for every valid green region
                cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(
                    output,
                    f'Green Region | Area: {int(area)}',
                    (x, max(y - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

        # Highlight the largest detected green object
        if largest_box is not None:
            x, y, w, h = largest_box
            cx = x + w // 2
            cy = y + h // 2

            cv2.rectangle(output, (x, y), (x + w, y + h), (0, 0, 255), 3)
            cv2.circle(output, (cx, cy), 5, (255, 0, 0), -1)

            cv2.putText(
                output,
                'Largest Green Object',
                (x, y + h + 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

            cv2.putText(
                output,
                f'Center: ({cx}, {cy})',
                (x, y + h + 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 0, 0),
                2
            )

        try:
            mask_msg = self.bridge.cv2_to_imgmsg(mask, encoding='mono8')
            mask_msg.header = msg.header
            self.mask_publisher.publish(mask_msg)

            detected_msg = self.bridge.cv2_to_imgmsg(output, encoding='bgr8')
            detected_msg.header = msg.header
            self.detected_publisher.publish(detected_msg)

        except Exception as e:
            self.get_logger().error(f'Failed to publish processed images: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = GreenObjectDetectorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()