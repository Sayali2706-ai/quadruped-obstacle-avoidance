#!/usr/bin/env python3
import math
import subprocess

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class QuadrupedAvoidance(Node):
    def __init__(self):
        super().__init__('quadruped_avoidance')
        self.x = 0.3
        self.y = 0.0
        self.yaw = 0.0
        self.turning = False
        self.busy = False

        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.get_logger().info('Autonomous Gazebo obstacle avoidance started.')

    def move_model(self):
        qz = math.sin(self.yaw / 2.0)
        qw = math.cos(self.yaw / 2.0)
        request = (
            'name: "quadruped" '
            f'position {{x: {self.x:.3f} y: {self.y:.3f} z: 0.4}} '
            f'orientation {{x: 0 y: 0 z: {qz:.6f} w: {qw:.6f}}}'
        )
        result = subprocess.run([
            'gz', 'service', '-s', '/world/obstacle_room/set_pose',
            '--reqtype', 'gz.msgs.Pose',
            '--reptype', 'gz.msgs.Boolean',
            '--timeout', '1000', '--req', request
        ], capture_output=True, text=True, timeout=2)
        if result.returncode != 0:
            self.get_logger().error('Gazebo pose update failed: ' + result.stderr[:200])

    def scan_callback(self, msg):
        if self.busy or not msg.ranges:
            return

        n = len(msg.ranges)
        # LaserScan angle 0 is straight ahead.
        front = msg.ranges[n // 2]
        left_values = msg.ranges[n // 2 + n // 12:n // 2 + n // 4]
        right_values = msg.ranges[n // 4:n // 2 - n // 12]

        def nearest(values):
            valid = [v for v in values if math.isfinite(v)
                     and msg.range_min < v < msg.range_max]
            return min(valid) if valid else msg.range_max

        front_distance = nearest(msg.ranges[n // 2 - n // 12:n // 2 + n // 12])
        left_distance = nearest(left_values)
        right_distance = nearest(right_values)

        self.busy = True
        try:
            if front_distance < 0.7:
                # Turn toward the side with more free space.
                self.yaw += 0.45 if left_distance >= right_distance else -0.45
                self.get_logger().info(
                    f'Obstacle {front_distance:.2f} m ahead: turning to avoid it.'
                )
            else:
                step = 0.04
                self.x += step * math.cos(self.yaw)
                self.y += step * math.sin(self.yaw)
                self.get_logger().info(
                    f'Path clear ({front_distance:.2f} m): moving forward.'
                )
            self.move_model()
        except subprocess.TimeoutExpired:
            self.get_logger().warning('Gazebo pose update timed out.')
        finally:
            self.busy = False


def main():
    rclpy.init()
    node = QuadrupedAvoidance()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
