import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import AppendEnvironmentVariable, ExecuteProcess
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory("le_robot_world")
    pkg_parent = os.path.dirname(pkg_share)
    world_path = os.path.join(pkg_share, "worlds", "le_robot_world.sdf")

    return LaunchDescription([
        AppendEnvironmentVariable(
            name="GZ_SIM_RESOURCE_PATH",
            value=pkg_parent,
        ),
        ExecuteProcess(
            cmd=["gz", "sim", "-r", world_path],
            output="screen",
        ),
        Node(
            package="ros_gz_bridge",
            executable="parameter_bridge",
            arguments=[
                "/camera/image_raw@sensor_msgs/msg/Image[gz.msgs.Image",
                "/camera/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo",
            ],
            output="screen",
        ),
        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            arguments=[
                "--x", "0.50", "--y", "0.0", "--z", "1.65",
                "--roll", "0", "--pitch", "0.75", "--yaw", "-3.14",
                "--frame-id", "world",
                "--child-frame-id", "camera_link",
            ],
            output="screen",
        ),
        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            arguments=[
                "--x", "0.023", "--y", "0", "--z", "0",
                "--roll", "-1.5708", "--pitch", "0", "--yaw", "-1.5708",
                "--frame-id", "camera_link",
                "--child-frame-id", "camera_optical_frame",
            ],
            output="screen",
        ),
    ])