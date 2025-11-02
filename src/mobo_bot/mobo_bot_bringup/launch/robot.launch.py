import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
  DeclareLaunchArgument,
  IncludeLaunchDescription)
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
  # Set the path to this package.
  base_pkg_path = get_package_share_directory('mobo_bot_base')
 
#  Add for diffdrive arduino
   # -------------------------------------------------------------------------
    # Gọi launch chính của robot thật (từ mobo_bot_base)
    # -------------------------------------------------------------------------
    robot_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [os.path.join(base_pkg_path, 'launch', 'robot.launch.py')]
        ),
        launch_arguments={
            # Không dùng thời gian mô phỏng (vì là robot thật)
            'use_sim_time': 'False',

            # Bật EKF (hợp nhất IMU + encoder)
            'use_ekf': 'True',

            # Bật cảm biến Lidar (A1M8 hoặc LD19)
            'use_lidar': 'True',

            # Có thể tắt nếu bạn chưa có camera
            'use_camera': 'False',

            # Dùng diffdrive_arduino thay cho epmc
            'use_diffdrive_arduino': 'True',
        }.items(),
    )
# 
  #-----------------------------------------------------------------------------

  # robot_launch = IncludeLaunchDescription(
  #           PythonLaunchDescriptionSource(
  #               [os.path.join(base_pkg_path,'launch','robot.launch.py')]
  #           ),
  #           launch_arguments={
  #             'use_sim_time': 'False',
  #             'use_ekf': 'True',
  #             'use_lidar': 'True',
  #             'use_camera': 'True',
  #           }.items(),
  # )

  #--------------------------------------------------------------------------------

  # Create the launch description
  ld = LaunchDescription()
 
  # Add the nodes to the launch description
  ld.add_action(robot_launch)

  return ld
