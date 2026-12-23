import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float32
import math


class MotorController(Node):

    def __init__(self):
        super().__init__('motor_controller')

        # Robot parameters
        self.wheel_base = 0.4
        self.wheel_radius = 0.1
       # Motor simulation parameters
        self.current_left_rpm = 0.0
        self.current_right_rpm = 0.0

        self.target_left_rpm = 0.0
        self.target_right_rpm = 0.0

        self.max_rpm_change = 5.0  # RPM change per update

        # Subscribe to velocity commands
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.velocity_callback,
            10
        )

        # Left motor RPM publisher
        self.left_pub = self.create_publisher(
            Float32,
            '/left_motor/rpm',
            10
        )

        # Right motor RPM publisher
        self.right_pub = self.create_publisher(
            Float32,
            '/right_motor/rpm',
            10
        )

        self.get_logger().info('Motor Controller Started')
        # Timer to simulate motor response at 10 Hz
        self.timer = self.create_timer(0.1, self.motor_simulation)

    def velocity_callback(self, msg):

        linear = msg.linear.x
        angular = msg.angular.z

        # Calculate motor velocities
        left_velocity = linear - (angular * self.wheel_base / 2)
        right_velocity = linear + (angular * self.wheel_base / 2)

        # Convert velocity into RPM
        left_rpm = (left_velocity / (2 * math.pi * self.wheel_radius)) * 60
        right_rpm = (right_velocity / (2 * math.pi * self.wheel_radius)) * 60

        # Set target RPM for both motors
        self.target_left_rpm = left_rpm
        self.target_right_rpm = right_rpm

        self.get_logger().info(
         f'Target Left RPM: {left_rpm:.2f}, '
         f'Target Right RPM: {right_rpm:.2f}')

    def motor_simulation(self):

        # Simulate left motor response
        difference = self.target_left_rpm - self.current_left_rpm

        if abs(difference) <= self.max_rpm_change:
            self.current_left_rpm = self.target_left_rpm
        else:
            self.current_left_rpm += (
                self.max_rpm_change if difference > 0
                else -self.max_rpm_change
            )

        # Simulate right motor response
        difference = self.target_right_rpm - self.current_right_rpm

        if abs(difference) <= self.max_rpm_change:
            self.current_right_rpm = self.target_right_rpm
        else:
            self.current_right_rpm += (
                self.max_rpm_change if difference > 0
                else -self.max_rpm_change
            )

        # Publish left motor RPM
        left_msg = Float32()
        left_msg.data = float(self.current_left_rpm)
        self.left_pub.publish(left_msg)

        # Publish right motor RPM
        right_msg = Float32()
        right_msg.data = float(self.current_right_rpm)
        self.right_pub.publish(right_msg)

def main(args=None):
    rclpy.init(args=args)

    node = MotorController()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
