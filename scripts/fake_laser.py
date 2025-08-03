#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math
import time

class FakeLaserPublisher(Node):
    def __init__(self):
        super().__init__('fake_laser')

        # Create publisher for LaserScan messages on /scan topic
        self.publisher_ = self.create_publisher(LaserScan, '/scan', 10)

        # Define laser parameters
        self.angle_min = -math.pi / 2  # -90 degrees
        self.angle_max = math.pi / 2   # +90 degrees
        self.angle_increment = math.radians(1.0)  # 1 degree resolution
        self.range_min = 0.12
        self.range_max = 3.5

        # Calculate number of beams
        self.num_readings = int((self.angle_max - self.angle_min) / self.angle_increment) + 1

        # Publishing rate (Hz)
        self.timer_period = 0.1  # 10 Hz
        self.timer = self.create_timer(self.timer_period, self.publish_scan)

    def publish_scan(self):
        scan_msg = LaserScan()

        # Populate LaserScan header
        scan_msg.header.stamp = self.get_clock().now().to_msg()
        scan_msg.header.frame_id = 'lidar_link'  # frame of your LiDAR in URDF

        # Set scan parameters
        scan_msg.angle_min = self.angle_min
        scan_msg.angle_max = self.angle_max
        scan_msg.angle_increment = self.angle_increment
        scan_msg.time_increment = self.timer_period / self.num_readings
        scan_msg.scan_time = self.timer_period
        scan_msg.range_min = self.range_min
        scan_msg.range_max = self.range_max

        # Generate fake scan data: all ranges set to a constant or sinusoid to simulate an arc of points
        ranges = []

        # Example: use a sinusoidal pattern for visual interest
        for i in range(self.num_readings):
            angle = self.angle_min + i * self.angle_increment

            # Fake obstacle distance changes with angle by adding variation
            distance = 1.5 + 0.5 * math.sin(3 * angle + time.time())
            
            # Clamp to min/max range
            if distance < self.range_min:
                distance = self.range_min
            if distance > self.range_max:
                distance = self.range_max

            ranges.append(distance)

        scan_msg.ranges = ranges

        # Optionally fill intensities with zeros or values
        scan_msg.intensities = [0.0] * self.num_readings

        # Publish the LaserScan message
        self.publisher_.publish(scan_msg)
        # self.get_logger().info('Published fake LaserScan with {} rays'.format(self.num_readings))

def main(args=None):
    rclpy.init(args=args)
    fake_laser_node = FakeLaserPublisher()
    rclpy.spin(fake_laser_node)
    fake_laser_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
