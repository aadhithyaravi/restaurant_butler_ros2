#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from restaurant_butler.robot_states import RobotStateMachine


class OrderManager(Node):

    def __init__(self):

        super().__init__("order_manager")

        self.robot = RobotStateMachine()

        self.get_logger().info("Order Manager Ready")

    # -------------------------------------------------

    def create_order(self, table_number):

        self.get_logger().info(
            f"New Order Received -> Table {table_number}"
        )

        self.robot.receive_order(table_number)

    # -------------------------------------------------

    def complete_order(self):

        self.get_logger().info(
            "Order Completed"
        )


def main(args=None):

    rclpy.init(args=args)

    node = OrderManager()

    try:

        node.create_order(1)

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()