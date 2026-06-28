#!/usr/bin/env python3

import time

import rclpy
from rclpy.node import Node

from restaurant_butler.robot_states import RobotStateMachine


class TestCaseRunner(Node):

    def __init__(self):

        super().__init__("test_case_runner")

        self.robot = RobotStateMachine()

        self.get_logger().info(
            "Restaurant Butler Assessment Test Runner"
        )

    # -------------------------------------------------

    def test_case_1(self):

        self.get_logger().info(
            "========== TEST CASE 1 =========="
        )

        self.get_logger().info(
            "Deliver Order -> Table 1"
        )

        self.robot.receive_order(1)

    # -------------------------------------------------

    def test_case_2(self):

        self.get_logger().info(
            "========== TEST CASE 2 =========="
        )

        self.get_logger().info(
            "Deliver Order -> Table 2"
        )

        self.robot.receive_order(2)

    # -------------------------------------------------

    def test_case_3(self):

        self.get_logger().info(
            "========== TEST CASE 3 =========="
        )

        self.get_logger().info(
            "Deliver Order -> Table 3"
        )

        self.robot.receive_order(3)

    # -------------------------------------------------

    def test_case_4(self):

        self.get_logger().warn(
            "========== TEST CASE 4 =========="
        )

        self.get_logger().warn(
            "Order Cancelled"
        )

        self.robot.change_state(
            self.robot.state.CANCELLED
        )

    # -------------------------------------------------

    def test_case_5(self):

        self.get_logger().info(
            "========== TEST CASE 5 =========="
        )

        self.get_logger().info(
            "Kitchen Busy"
        )

        time.sleep(5)

        self.robot.receive_order(1)

    # -------------------------------------------------

    def test_case_6(self):

        self.get_logger().info(
            "========== TEST CASE 6 =========="
        )

        self.get_logger().info(
            "Multiple Orders"
        )

        self.robot.receive_order(1)

        time.sleep(2)

        self.robot.receive_order(2)

        time.sleep(2)

        self.robot.receive_order(3)

    # -------------------------------------------------

    def test_case_7(self):

        self.get_logger().error(
            "========== TEST CASE 7 =========="
        )

        self.get_logger().error(
            "Emergency Stop"
        )

        self.robot.change_state(
            self.robot.state.EMERGENCY_STOP
        )

    # -------------------------------------------------

    def run_all(self):

        self.test_case_1()

        time.sleep(3)

        self.test_case_2()

        time.sleep(3)

        self.test_case_3()

        time.sleep(3)

        self.test_case_4()

        time.sleep(2)

        self.test_case_5()

        time.sleep(2)

        self.test_case_6()

        time.sleep(2)

        self.test_case_7()


def main(args=None):

    rclpy.init(args=args)

    runner = TestCaseRunner()

    try:

        runner.run_all()

    except KeyboardInterrupt:

        pass

    finally:

        runner.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()