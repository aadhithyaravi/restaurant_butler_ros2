#!/usr/bin/env python3

import time

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TwistStamped


class MotionExecutor(Node):

    def __init__(self):

        super().__init__("motion_executor")

        self.publisher = self.create_publisher(
            TwistStamped,
            "/diff_drive_controller/cmd_vel",
            10
        )

        self.get_logger().info("Motion Executor Ready")

    # ---------------------------------------------------------
    # Publish Velocity
    # ---------------------------------------------------------

    def publish_velocity(self, linear=0.0, angular=0.0):

        msg = TwistStamped()

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "base_link"

        msg.twist.linear.x = float(linear)
        msg.twist.angular.z = float(angular)

        self.publisher.publish(msg)

    # ---------------------------------------------------------
    # Generic Motion
    # ---------------------------------------------------------

    def move(self, linear, angular, duration):

        end_time = time.time() + duration

        while time.time() < end_time:

            self.publish_velocity(linear, angular)

            rclpy.spin_once(
                self,
                timeout_sec=0.02
            )

            time.sleep(0.02)

        self.stop()

    # ---------------------------------------------------------
    # Basic Motions
    # ---------------------------------------------------------

    def move_forward(self, speed, duration):

        self.get_logger().info(
            f"Forward  speed={speed:.2f} duration={duration:.2f}"
        )

        self.move(speed, 0.0, duration)

    def move_backward(self, speed, duration):

        self.get_logger().info(
            f"Backward speed={speed:.2f} duration={duration:.2f}"
        )

        self.move(-speed, 0.0, duration)

    def rotate_left(self, speed, duration):

        self.get_logger().info(
            f"Rotate Left speed={speed:.2f} duration={duration:.2f}"
        )

        self.move(0.0, speed, duration)

    def rotate_right(self, speed, duration):

        self.get_logger().info(
            f"Rotate Right speed={speed:.2f} duration={duration:.2f}"
        )

        self.move(0.0, -speed, duration)

    # ---------------------------------------------------------
    # Stop
    # ---------------------------------------------------------

    def stop(self):

        self.publish_velocity(0.0, 0.0)

    # ---------------------------------------------------------
    # Execute Complete Route
    # ---------------------------------------------------------

    def execute_route(self, route):

        self.get_logger().info(
            "Executing Route..."
        )

        for step in route:

            action = step["action"]

            speed = float(step["speed"])

            duration = float(step["duration"])

            self.get_logger().info(
                f"{action.upper()} | speed={speed} duration={duration}"
            )

            if action == "forward":

                self.move_forward(speed, duration)

            elif action == "backward":

                self.move_backward(speed, duration)

            elif action == "left":

                self.rotate_left(speed, duration)

            elif action == "right":

                self.rotate_right(speed, duration)

            elif action == "stop":

                self.stop()

            else:

                self.get_logger().warn(
                    f"Unknown action: {action}"
                )

        self.get_logger().info(
            "Route Completed"
        )


def main(args=None):

    rclpy.init(args=args)

    node = MotionExecutor()

    try:

        # Standalone test route

        demo_route = [
        # forward
    {
        "action": "forward",
        "speed": 3.0,
        "duration": 10.2
    },

    {
        "action": "stop",
        "speed": 0.0,
        "duration": 0.0
    },


]

        node.execute_route(demo_route)

    except KeyboardInterrupt:

        pass

    finally:

        node.stop()

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()