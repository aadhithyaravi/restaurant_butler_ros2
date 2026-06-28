
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch.substitutions import Command
from launch_ros.actions import Node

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

    controllers = os.path.join(
        package_share,
        "config",
        "controllers.yaml"
    )

    robot_description = Command([
        "xacro ",
        robot
    ])

    # Gazebo Harmonic
    gazebo = ExecuteProcess(
        cmd=[
            "gz",
            "sim",
            "-r",
            world
        ],
        output="screen"
    )

    # Robot State Publisher
    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[
            {
                "robot_description": robot_description,
                "use_sim_time": True,
            }
        ]
    )

    # Spawn Robot
    spawn_robot = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-name", "restaurant_bot",
            "-topic", "robot_description",
            "-x", "0.0",
            "-y", "0.0",
            "-z", "0.2",
        ],
        output="screen"
    )

    # Gazebo <-> ROS Bridge
    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan",
        ],
        output="screen"
    )

    # Controller Manager
    control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[
            {"robot_description": robot_description},
            controllers,
        ],
        output="screen",
    )

    # Joint State Broadcaster
    joint_state_broadcaster = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager",
        ],
        output="screen",
    )

    # Diff Drive Controller
    diff_drive_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "diff_drive_controller",
            "--controller-manager",
            "/controller_manager",
        ],
        output="screen",
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        spawn_robot,
        bridge,
      
        joint_state_broadcaster,
        diff_drive_controller,
    ])