#!/usr/bin/env python3

import rclpy
from rclpy.node import Node


class CancelManager(Node):

    def __init__(self):

        super().__init__("cancel_manager")

        self.get_logger().info(
            "Cancel Manager Ready"
        )

    def cancel_order(self, order_id=None):

        if order_id is None:

            self.get_logger().warn(
                "Current order cancelled."
            )

        else:

            self.get_logger().warn(
                f"Order {order_id} cancelled."
            )

        return True


def main(args=None):

    rclpy.init(args=args)

    node = CancelManager()

    try:

        node.cancel_order()

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()