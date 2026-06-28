#!/usr/bin/env python3

from enum import Enum

import rclpy
from rclpy.node import Node

from restaurant_butler.navigator import Navigator


class RobotState(Enum):

    IDLE = 0

    GO_TO_KITCHEN = 1

    PICKUP_ORDER = 2

    GO_TO_TABLE = 3

    WAIT_CONFIRMATION = 4

    RETURN_HOME = 5

    ORDER_COMPLETED = 6

    CANCELLED = 7

    EMERGENCY_STOP = 8


class RobotStateMachine(Node):

    def __init__(self):

        super().__init__("robot_state_machine")

        self.navigator = Navigator()

        self.state = RobotState.IDLE

        self.current_table = None

        self.get_logger().info("Robot State Machine Ready")

    # --------------------------------------------------------

    def receive_order(self, table):

        self.current_table = table

        self.change_state(
            RobotState.GO_TO_KITCHEN
        )

    # --------------------------------------------------------

    def change_state(self, new_state):

        self.state = new_state

        self.get_logger().info(
            f"STATE --> {self.state.name}"
        )

        self.execute_state()

    # --------------------------------------------------------

    def execute_state(self):

        # ---------------- Kitchen ----------------

        if self.state == RobotState.GO_TO_KITCHEN:

            self.navigator.go_to_kitchen()

            self.change_state(
                RobotState.PICKUP_ORDER
            )

        # ---------------- Pickup ----------------

        elif self.state == RobotState.PICKUP_ORDER:

            self.get_logger().info(
                "Picking up order..."
            )

            if self.current_table == 1:

                self.navigator.kitchen_to_table1()

            elif self.current_table == 2:

                self.navigator.kitchen_to_table2()

            elif self.current_table == 3:

                self.navigator.kitchen_to_table3()

            self.change_state(
                RobotState.WAIT_CONFIRMATION
            )

        # ---------------- Confirmation ----------------

        elif self.state == RobotState.WAIT_CONFIRMATION:

            self.get_logger().info(
                "Waiting for customer confirmation..."
            )

            self.change_state(
                RobotState.RETURN_HOME
            )

        # ---------------- Return ----------------

        elif self.state == RobotState.RETURN_HOME:

            if self.current_table == 1:

                self.navigator.table1_to_home()

            elif self.current_table == 2:

                self.navigator.table2_to_home()

            elif self.current_table == 3:

                self.navigator.table3_to_home()

            self.change_state(
                RobotState.ORDER_COMPLETED
            )

        # ---------------- Finished ----------------

        elif self.state == RobotState.ORDER_COMPLETED:

            self.get_logger().info(
                "Delivery Completed"
            )

            self.state = RobotState.IDLE

        # ---------------- Cancel ----------------

        elif self.state == RobotState.CANCELLED:

            self.get_logger().warn(
                "Order Cancelled"
            )

            self.state = RobotState.IDLE

        # ---------------- Emergency ----------------

        elif self.state == RobotState.EMERGENCY_STOP:

            self.navigator.motion.stop()

            self.get_logger().error(
                "Emergency Stop Activated"
            )

            self.state = RobotState.IDLE


def main(args=None):

    rclpy.init(args=args)

    robot = RobotStateMachine()

    try:

        robot.receive_order(1)

    except KeyboardInterrupt:

        pass

    finally:

        robot.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()