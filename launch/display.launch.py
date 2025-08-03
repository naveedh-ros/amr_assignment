from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('amr_sim')
    xacro_file = os.path.join(pkg_share, 'urdf', 'amr.urdf.xacro')
    rviz_config_file = os.path.join(pkg_share, 'rviz', 'amr_config.rviz')
    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': Command(['xacro ', xacro_file])}],
            output='screen'
        ),
        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
            name='joint_state_publisher',
            output='screen'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_config_file], 
            output='screen'
        ),
        Node(
            package='amr_sim',
            executable='amr_controller.py',
            output='screen'
        ),
        Node(
            package='amr_sim',
            executable='fake_laser.py',
            output='screen'
        )

    ])
