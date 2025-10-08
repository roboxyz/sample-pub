import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

#Hello testing
class SimplePublisher(Node):
    def __init__(self):
        super().__init__('simple_publisher')
        self.declare_parameter("message",369)
        self.msg_int=self.get_parameter("message").get_parameter_value().integer_value
        self.publisher_ = self.create_publisher(Int32, 'simple_publisher', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.publish_message)
        self.count = 0

    def publish_message(self):
        msg = Int32()
        msg.data = self.msg_int
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = SimplePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
