#!/usr/bin/env python3

import rclpy
from rclpy.node import Node


class ConfirmationManager(Node):

    def __init__(self):

        super().__init__("confirmation_manager")

        self.get_logger().info(
            "Confirmation Manager Ready"
        )

    def confirm_delivery(self):

        self.get_logger().info(
            "Customer confirmed delivery."
        )

        return True


def main(args=None):

    rclpy.init(args=args)

    node = ConfirmationManager()

    try:

        node.confirm_delivery()

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()