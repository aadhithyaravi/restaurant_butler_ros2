#!/usr/bin/env python3

import sys

import rclpy

from restaurant_butler.motion_executor import MotionExecutor
from restaurant_butler.waypoint_manager import WaypointManager


def main(args=None):

    rclpy.init(args=args)

    motion = MotionExecutor()
    waypoint_manager = WaypointManager()

    if len(sys.argv) != 2:

        print("")
        print("Usage:")
        print("ros2 run restaurant_butler calibration <route_name>")
        print("")
        print("Available Routes:")

        for name in waypoint_manager.routes.keys():
            print("  ", name)

        motion.destroy_node()
        waypoint_manager.destroy_node()

        rclpy.shutdown()
        return

    route_name = sys.argv[1]

    route = waypoint_manager.get_route(route_name)

    if route is None:

        print(f"Route '{route_name}' not found.")

        motion.destroy_node()
        waypoint_manager.destroy_node()

        rclpy.shutdown()
        return

    motion.execute_route(route)

    motion.destroy_node()
    waypoint_manager.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()