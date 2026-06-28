#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

from sensor_msgs.msg import Joy
from geometry_msgs.msg import TwistStamped


class XboxDrive(Node):

    def __init__(self):

        super().__init__("xbox_drive")

        self.publisher = self.create_publisher(
            TwistStamped,
            "/diff_drive_controller/cmd_vel",
            10
        )

        self.subscription = self.create_subscription(
            Joy,
            "/joy",
            self.joy_callback,
            10
        )

        self.linear_speed = 1.0
        self.angular_speed = 0.6

        self.current_linear = 0.0
        self.current_angular = 0.0

        self.timer = self.create_timer(
            0.05,
            self.publish_cmd
        )

        self.get_logger().info("Xbox Drive Ready")

    def joy_callback(self, msg):

        self.current_linear = 0.0
        self.current_angular = 0.0

        # -----------------------------
        # D-Pad Up / Down
        # axis 7
        # Up   = 1.0
        # Down = -1.0
        # -----------------------------

        if msg.axes[7] == 1.0:

            self.current_linear = self.linear_speed

        elif msg.axes[7] == -1.0:

            self.current_linear = -self.linear_speed

        # -----------------------------
        # D-Pad Left / Right
        # axis 6
        # Left  = 1.0
        # Right = -1.0
        # -----------------------------

        if msg.axes[6] == 1.0:

            self.current_angular = 1.2

        elif msg.axes[6] == -1.0:

            self.current_angular = -1.2

    def publish_cmd(self):

        msg = TwistStamped()

        msg.header.stamp = self.get_clock().now().to_msg()

        msg.header.frame_id = "base_link"

        msg.twist.linear.x = self.current_linear

        msg.twist.angular.z = self.current_angular

        self.publisher.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = XboxDrive()

    try:

        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":

    main()