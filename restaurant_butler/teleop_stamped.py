#!/usr/bin/env python3

import sys
import tty
import termios
import select

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TwistStamped


class Teleop(Node):

    def __init__(self):

        super().__init__("teleop_stamped")

        self.pub = self.create_publisher(
            TwistStamped,
            "/diff_drive_controller/cmd_vel",
            10
        )

        self.linear_speed = 2.0
        self.angular_speed = 1.2

        self.print_help()

    def print_help(self):

        print()
        print("===================================")
        print(" Restaurant Butler Teleop")
        print("===================================")
        print(" W : Forward")
        print(" S : Backward")
        print(" A : Rotate Left")
        print(" D : Rotate Right")
        print(" Space : Stop")
        print(" + : Increase Speed")
        print(" - : Decrease Speed")
        print(" Q : Quit")
        print("===================================")
        print()

    def publish(self, linear, angular):

        msg = TwistStamped()

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "base_link"

        msg.twist.linear.x = linear
        msg.twist.angular.z = angular

        self.pub.publish(msg)

    def get_key(self):

        fd = sys.stdin.fileno()

        old = termios.tcgetattr(fd)

        try:

            tty.setraw(fd)

            rlist, _, _ = select.select(
                [sys.stdin],
                [],
                [],
                0.1
            )

            if rlist:
                key = sys.stdin.read(1)
            else:
                key = ""

        finally:

            termios.tcsetattr(
                fd,
                termios.TCSADRAIN,
                old
            )

        return key


def main(args=None):

    rclpy.init(args=args)

    node = Teleop()

    try:

        while rclpy.ok():

            key = node.get_key()

            if key == "w":

                node.publish(
                    node.linear_speed,
                    0.0
                )

            elif key == "s":

                node.publish(
                    -node.linear_speed,
                    0.0
                )

            elif key == "a":

                node.publish(
                    0.0,
                    node.angular_speed
                )

            elif key == "d":

                node.publish(
                    0.0,
                    -node.angular_speed
                )

            elif key == " ":

                node.publish(
                    0.0,
                    0.0
                )

            elif key == "+":

                node.linear_speed += 0.2

                print(f"Linear Speed : {node.linear_speed:.2f}")

            elif key == "-":

                node.linear_speed = max(
                    0.2,
                    node.linear_speed - 0.2
                )

                print(f"Linear Speed : {node.linear_speed:.2f}")

            elif key == "q":

                break

            rclpy.spin_once(
                node,
                timeout_sec=0.01
            )

    except KeyboardInterrupt:

        pass

    finally:

        node.publish(
            0.0,
            0.0
        )

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()