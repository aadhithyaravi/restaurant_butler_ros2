#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from restaurant_butler.motion_executor import MotionExecutor
from restaurant_butler.waypoint_manager import WaypointManager


class Navigator(Node):

    def __init__(self):

        super().__init__("navigator")

        self.motion = MotionExecutor()
        self.routes = WaypointManager()

        self.get_logger().info("Navigator Ready")

    # -------------------------------------------------------
    # Execute Named Route
    # -------------------------------------------------------

    def navigate(self, route_name):

        self.get_logger().info(
            f"Executing Route : {route_name}"
        )

        route = self.routes.get_route(route_name)

        if route is None:

            self.get_logger().error(
                "Route does not exist."
            )

            return False

        self.motion.execute_route(route)

        self.get_logger().info(
            f"Finished Route : {route_name}"
        )

        return True

    # -------------------------------------------------------
    # Convenience Wrappers
    # -------------------------------------------------------

    def go_to_kitchen(self):

        return self.navigate(
            "home_to_kitchen"
        )

    def kitchen_to_table1(self):

        return self.navigate(
            "kitchen_to_table1"
        )

    def kitchen_to_table2(self):

        return self.navigate(
            "kitchen_to_table2"
        )

    def kitchen_to_table3(self):

        return self.navigate(
            "kitchen_to_table3"
        )

    def table1_to_home(self):

        return self.navigate(
            "table1_to_home"
        )

    def table2_to_home(self):

        return self.navigate(
            "table2_to_home"
        )

    def table3_to_home(self):

        return self.navigate(
            "table3_to_home"
        )


def main(args=None):

    rclpy.init(args=args)

    navigator = Navigator()

    try:

        navigator.go_to_kitchen()

    except KeyboardInterrupt:

        pass

    finally:

        navigator.motion.stop()

        navigator.motion.destroy_node()

        navigator.routes.destroy_node()

        navigator.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()