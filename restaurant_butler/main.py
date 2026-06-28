#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from restaurant_butler.order_manager import OrderManager
from restaurant_butler.confirmation_manager import ConfirmationManager
from restaurant_butler.cancel_manager import CancelManager


class RestaurantButler(Node):

    def __init__(self):

        super().__init__("restaurant_butler")

        self.order_manager = OrderManager()
        self.confirmation_manager = ConfirmationManager()
        self.cancel_manager = CancelManager()

        self.get_logger().info("")
        self.get_logger().info("======================================")
        self.get_logger().info(" Restaurant Butler System Started ")
        self.get_logger().info("======================================")
        self.get_logger().info("")

    # -------------------------------------------------
    # Demo Scenario
    # -------------------------------------------------

    def run_demo(self):

        self.get_logger().info(
            "Starting Demo Order..."
        )

        # Create Order
        self.order_manager.create_order(1)

        # Confirm Delivery
        self.confirmation_manager.confirm_delivery()

        # Example:
        # self.cancel_manager.cancel_order()


def main(args=None):

    rclpy.init(args=args)

    app = RestaurantButler()

    try:

        app.run_demo()

        rclpy.spin(app)

    except KeyboardInterrupt:

        pass

    finally:

        app.destroy_node()

        app.order_manager.destroy_node()

        app.confirmation_manager.destroy_node()

        app.cancel_manager.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()