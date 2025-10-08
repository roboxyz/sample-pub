from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='simple_pub',
            executable='pub',
            name='node',
            output='screen',
            remappings=[('message','newtopic')]
            ),
        ])