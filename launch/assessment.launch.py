from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory

import os


def generate_launch_description():

    package = get_package_share_directory("restaurant_butler")

    world = os.path.join(package, "worlds", "restaurant.world")

    return LaunchDescription([

        # ---------------- Gazebo ----------------
        ExecuteProcess(
            cmd=["gz", "sim", "-r", world],
            output="screen"
        ),

        # ---------------- State Machine ----------------
        Node(
            package="restaurant_butler",
            executable="main",
            output="screen"
        ),

        # ---------------- Test Runner (optional toggle later) ----------------
        Node(
            package="restaurant_butler",
            executable="test_case_runner",
            output="screen"
        )
    ])