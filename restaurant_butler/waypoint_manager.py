#!/usr/bin/env python3

import os
import yaml

import rclpy
from rclpy.node import Node

from ament_index_python.packages import get_package_share_directory


class WaypointManager(Node):

    def __init__(self):

        super().__init__("waypoint_manager")

        self.routes = {}

        self.load_routes()

    # ---------------------------------------------------------
    # Load YAML
    # ---------------------------------------------------------

    def load_routes(self):

        package_share = get_package_share_directory(
            "restaurant_butler"
        )

        yaml_file = os.path.join(
            package_share,
            "config",
            "waypoints.yaml"
        )

        if not os.path.exists(yaml_file):

            self.get_logger().error(
                f"Route file not found:\n{yaml_file}"
            )

            return

        with open(yaml_file, "r") as file:

            self.routes = yaml.safe_load(file)

        self.get_logger().info(
            f"Loaded {len(self.routes)} routes."
        )

    # ---------------------------------------------------------
    # Return one route
    # ---------------------------------------------------------

    def get_route(self, route_name):

        if route_name not in self.routes:

            self.get_logger().error(
                f"Route '{route_name}' not found."
            )

            return None

        return self.routes[route_name]["motions"]

    # ---------------------------------------------------------
    # List all routes
    # ---------------------------------------------------------

    def list_routes(self):

        return list(self.routes.keys())


def main(args=None):

    rclpy.init(args=args)

    node = WaypointManager()

    print("\n========== ROUTES ==========")

    for route in node.list_routes():

        print(route)

    print("============================\n")

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()