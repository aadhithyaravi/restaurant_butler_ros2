from setuptools import find_packages, setup
from glob import glob
import os

package_name = "restaurant_butler"

setup(
    name=package_name,
    version="0.0.1",
    packages=find_packages(exclude=["test"]),
    data_files=[
        (
            "share/ament_index/resource_index/packages",
            ["resource/" + package_name],
        ),
        (
            "share/" + package_name,
            ["package.xml"],
        ),
        (
            os.path.join("share", package_name, "launch"),
            glob("launch/*.py"),
        ),
        (
            os.path.join("share", package_name, "urdf"),
            glob("urdf/*"),
        ),
        (
            os.path.join("share", package_name, "worlds"),
            glob("worlds/*"),
        ),
        (
            os.path.join("share", package_name, "config"),
            glob("config/*"),
        ),
        (
            os.path.join("share", package_name, "maps"),
            glob("maps/*"),
        ),
        (
            os.path.join("share", package_name, "rviz"),
            glob("rviz/*"),
        ),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Aadhithya Ravi",
    maintainer_email="your@email.com",
    description="Restaurant Butler Robot",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
          'main = restaurant_butler.main:main',
          'motion_executor = restaurant_butler.motion_executor:main',
          'waypoint_manager = restaurant_butler.waypoint_manager:main',
          'navigator = restaurant_butler.navigator:main',
          'robot_states = restaurant_butler.robot_states:main',
          'order_manager = restaurant_butler.order_manager:main',
          'confirmation_manager = restaurant_butler.confirmation_manager:main',
          'cancel_manager = restaurant_butler.cancel_manager:main',
          'test_case_runner = restaurant_butler.test_case_runner:main',
          'calibration = restaurant_butler.calibration:main',
          'teleop_stamped = restaurant_butler.teleop_stamped:main',
          'twist_to_stamped = restaurant_butler.twist_to_stamped:main',
          "xbox_drive = restaurant_butler.xbox_drive:main",
        ],
    },
)