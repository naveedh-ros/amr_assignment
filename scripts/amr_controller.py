#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class AmrController(Node):
    def __init__(self):
        super().__init__('amr_controller')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.5, self.move_square)
        self.count = 0

 def move_square(self):
    msg = Twist()
    if self.state == "forward":
        msg.linear.x = 1.0
        msg.angular.z = 0.0
        self.forward_ticks += 1
        if self.forward_ticks >= ticks_to_go_straight:
            self.state = "turn"
            self.forward_ticks = 0
    elif self.state == "turn":
        msg.linear.x = 0.0
        msg.angular.z = math.pi / 2  # Or adjust for your timer resolution
        self.turn_ticks += 1
        if self.turn_ticks >= ticks_to_turn_90_deg:
            self.state = "forward"
            self.turn_ticks = 0
    self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = AmrController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
