from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory

import os


def generate_launch_description():

    package_share = get_package_share_directory("restaurant_butler")

    simulation_launch = os.path.join(
        package_share,
        "launch",
        "simulation.launch.py"
    )

    slam_params = os.path.join(
        package_share,
        "config",
        "slam.yaml"
    )

    simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            simulation_launch
        )
    )

    slam = Node(

        package="slam_toolbox",

        executable="async_slam_toolbox_node",

        name="slam_toolbox",

        output="screen",

        parameters=[
            slam_params,
            {
                "use_sim_time": True
            }
        ]

    )

    return LaunchDescription([

        simulation,

        slam

    ])