import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math


class JointMover(Node):

    def __init__(self):
        super().__init__('joint_mover')

        self.pub = self.create_publisher(
            JointState, '/joint_states', 10)

        self.t = 0.0
        self.dt = 0.05

        self.create_timer(self.dt, self.timer_callback)

        self.get_logger().info('Joint movement started')

    def timer_callback(self):

        self.t += self.dt

        shoulder = 1.57 * math.sin(0.5 * self.t)
        slide = 0.1 + 0.1 * math.sin(self.t)
        spin = 2.0 * self.t

        msg = JointState()

        msg.header.stamp = self.get_clock().now().to_msg()

        msg.name = ['shoulder', 'slide', 'spin']

        msg.position = [shoulder, slide, spin]

        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = JointMover()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()