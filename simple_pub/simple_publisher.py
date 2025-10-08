import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class NumberPublisher(Node):
    def __init__(self):
        super().__init__('number_publisher')
        self.publisher_ = self.create_publisher(Int32, 'numbers', 10)
        self.count = 1
        self.timer = self.create_timer(0.5, self.publish_number)  # every 0.5 sec
    def publish_number(self):
        if self.count <= 50:
            msg = Int32()
            msg.data = self.count
            self.publisher_.publish(msg)
            self.get_logger().info(f'Published: {msg.data}')
            self.count += 1
        else:
            self.get_logger().info("Finished publishing numbers")
            self.destroy_timer(self.timer)


def main(args=None):
    rclpy.init(args=args)
    node = NumberPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
