from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

from ament_index_python.packages import get_package_share_directory

import os


def generate_launch_description():

    package_name = "restaurant_butler"
    package_share = get_package_share_directory(package_name)

    world = os.path.join(
        package_share,
        "worlds",
        "restaurant.world"
    )

    robot = os.path.join(
        package_share,
        "urdf",
        "restaurant_bot.urdf.xacro"
    )

    config_file = os.path.join(
        package_share,
        "config",
        "controllers.yaml"
    )

    robot_description = ParameterValue(
        Command([
            "xacro ",
            robot,
            " config_file:=" + config_file
        ]),
        value_type=str
    )

    # -------------------------------------------------
    # Gazebo
    # -------------------------------------------------

    gazebo = ExecuteProcess(
        cmd=[
            "gz",
            "sim",
            "-r",
            world
        ],
        output="screen"
    )

    # -------------------------------------------------
    # Robot State Publisher
    # -------------------------------------------------

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[
            {
                "robot_description": robot_description,
                "use_sim_time": True
            }
        ]
    )

    # -------------------------------------------------
    # Spawn Robot
    # -------------------------------------------------

    spawn_robot = TimerAction(
        period=3.0,
        actions=[
            Node(
                package="ros_gz_sim",
                executable="create",
                arguments=[
                "-topic", "robot_description",
                "-name", "restaurant_bot",

                "-x", "5.5",
                "-y", "-4.5",
                "-z", "0.10",

                "-Y", "3.14159"
            ],
                output="screen"
            )
        ]
    )

    # -------------------------------------------------
    # ROS ↔ Gazebo Clock Bridge
    # -------------------------------------------------

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock]"
        ],
        output="screen"
    )

    # -------------------------------------------------
    # Joint State Broadcaster
    # -------------------------------------------------

    joint_state_broadcaster = TimerAction(
        period=8.0,
        actions=[
            Node(
                package="controller_manager",
                executable="spawner",
                arguments=[
                    "joint_state_broadcaster",
                    "--controller-manager",
                    "/controller_manager"
                ],
                output="screen"
            )
        ]
    )

    # -------------------------------------------------
    # Diff Drive Controller
    # -------------------------------------------------

    diff_drive_controller = TimerAction(
        period=10.0,
        actions=[
            Node(
                package="controller_manager",
                executable="spawner",
                arguments=[
                    "diff_drive_controller",
                    "--controller-manager",
                    "/controller_manager"
                ],
                output="screen"
            )
        ]
    )

    return LaunchDescription([

        gazebo,

        robot_state_publisher,

        bridge,

        spawn_robot,

        joint_state_broadcaster,

        diff_drive_controller

    ])