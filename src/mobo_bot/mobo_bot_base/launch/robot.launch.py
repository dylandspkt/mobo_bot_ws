# Add for diffdrive arduino

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, RegisterEventHandler, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch.event_handlers import OnProcessExit
from launch_ros.actions import Node
from launch.conditions import IfCondition, UnlessCondition


def generate_launch_description():
    # ---------------------------------------------------------------
    # Paths
    # ---------------------------------------------------------------
    description_pkg_path = get_package_share_directory('mobo_bot_description')
    base_pkg_path = get_package_share_directory('mobo_bot_base')

    # Các file cấu hình
    robot_controllers = os.path.join(base_pkg_path, 'config', 'arduino_diff_drive_controller.yaml')
    ekf_config_path = os.path.join(base_pkg_path, 'config', 'ekf.yaml')
    arduino_params = os.path.join(base_pkg_path, 'config', 'arduino_params.yaml')

    # ---------------------------------------------------------------
    # Launch arguments
    # ---------------------------------------------------------------
    odom_topic = LaunchConfiguration('odom_topic')
    use_ekf = LaunchConfiguration('use_ekf')
    use_lidar = LaunchConfiguration('use_lidar')
    use_camera = LaunchConfiguration('use_camera')

    declare_odom_topic_cmd = DeclareLaunchArgument(
        name='odom_topic', default_value='odom', description='topic to remap /odometry/filtered to')
    declare_use_ekf_cmd = DeclareLaunchArgument(
        name='use_ekf', default_value='True', description='Fuse odometry and IMU data')
    declare_lidar_cmd = DeclareLaunchArgument(
        name='use_lidar', default_value='True', description='Use LiDAR sensor')
    declare_camera_cmd = DeclareLaunchArgument(
        name='use_camera', default_value='False', description='Use USB camera')

    # ---------------------------------------------------------------
    # Robot Description (URDF)
    # ---------------------------------------------------------------
    rsp_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [os.path.join(description_pkg_path, 'launch', 'rsp.launch.py')]
        ),
        launch_arguments={'use_sim_time': 'False', 'run_gz_sim': 'False'}.items(),
    )

    # ---------------------------------------------------------------
    # Controller Manager (diffdrive_arduino)
    # ---------------------------------------------------------------
    controller_manager_with_ekf = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[robot_controllers],
        output="both",
        condition=IfCondition(use_ekf),
        remappings=[
            ("~/robot_description", "/robot_description"),
            ("/diffbot_base_controller/cmd_vel_unstamped", "/cmd_vel"),
            ("/diffbot_base_controller/odom", "/wheel/odometry"),
        ],
    )

    controller_manager_without_ekf = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[robot_controllers],
        output="both",
        condition=UnlessCondition(use_ekf),
        remappings=[
            ("~/robot_description", "/robot_description"),
            ("/diffbot_base_controller/cmd_vel_unstamped", "/cmd_vel"),
            ("/diffbot_base_controller/odom", odom_topic),
        ],
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"],
    )

    diff_drive_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["diffbot_base_controller"],
    )

    start_diff_drive_controller_after_jsb = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=joint_state_broadcaster_spawner,
            on_exit=[diff_drive_controller_spawner],
        )
    )

    # ---------------------------------------------------------------
    # diffdrive_arduino node (liên kết Arduino + L298N)
    # ---------------------------------------------------------------
    diffdrive_arduino_node = Node(
        package='diffdrive_arduino',
        executable='diffdrive_arduino_node',
        name='diffdrive_arduino',
        output='screen',
        parameters=[arduino_params],
    )

    # ---------------------------------------------------------------
    # IMU (MPU9250 qua I2C)
    # ---------------------------------------------------------------
    imu_node = Node(
        package='ros2_imu_mpu9250',
        executable='mpu9250_node',
        name='mpu9250',
        output='screen',
        parameters=[{
            'frame_id': 'imu_link',
            'i2c_bus': 1,
            'i2c_address': 0x68,
            'rate': 100,
            'use_mag': True,
        }],
    )

    # ---------------------------------------------------------------
    # EKF (robot_localization)
    # ---------------------------------------------------------------
    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[ekf_config_path],
        condition=IfCondition(use_ekf),
        remappings=[("odometry/filtered", odom_topic)],
    )

    # ---------------------------------------------------------------
    # LiDAR (RPLidar hoặc LD19)
    # ---------------------------------------------------------------
    lidar_node = Node(
        package='rplidar_ros',
        executable='rplidar_composition',
        name='lidar',
        parameters=[{
            'serial_port': '/dev/ttyUSB0',
            'frame_id': 'lidar_link',
            'angle_compensate': True,
        }],
        condition=IfCondition(use_lidar),
        output='screen',
    )

    # ---------------------------------------------------------------
    # Camera (USB, tuỳ chọn)
    # ---------------------------------------------------------------
    camera_node = Node(
        package='opencv_ros_camera',
        executable='camera_publisher',
        name='camera_publisher',
        output='screen',
        parameters=[{
            'frame_id': "camera_optical",
            'port_no': 0,
            'frame_width': 640,
            'frame_height': 480,
            'compression_format': "jpeg",
            'publish_frequency': 30.0,
        }],
        condition=IfCondition(use_camera),
    )

    # ---------------------------------------------------------------
    # Launch description
    # ---------------------------------------------------------------
    ld = LaunchDescription()

    ld.add_action(declare_odom_topic_cmd)
    ld.add_action(declare_use_ekf_cmd)
    ld.add_action(declare_lidar_cmd)
    ld.add_action(declare_camera_cmd)

    ld.add_action(rsp_launch)
    ld.add_action(controller_manager_with_ekf)
    ld.add_action(controller_manager_without_ekf)
    ld.add_action(joint_state_broadcaster_spawner)
    ld.add_action(start_diff_drive_controller_after_jsb)
    ld.add_action(diffdrive_arduino_node)
    ld.add_action(imu_node)
    ld.add_action(ekf_node)
    ld.add_action(lidar_node)
    ld.add_action(camera_node)

    return ld






# #################################
# import os
# from ament_index_python.packages import get_package_share_directory
# from launch import LaunchDescription
# from launch_ros.actions import Node

# def generate_launch_description():
#     base_pkg_path = get_package_share_directory('mobo_bot_base')
#     config_dir = os.path.join(base_pkg_path, 'config')

#     diffdrive_node = Node(
#         package='diffdrive_arduino',
#         executable='diffdrive_arduino_node',
#         name='diffdrive_arduino',
#         output='screen',
#         parameters=[os.path.join(config_dir, 'arduino_params.yaml')]
#     )

#     # IMU (I2C trực tiếp)
#     imu_node = Node(
#         package='ros2_imu_mpu9250',
#         executable='mpu9250_node',
#         name='mpu9250',
#         output='screen',
#         parameters=[{
#             'frame_id': 'imu_link',
#             'i2c_bus': 1,
#             'i2c_address': 0x68,
#             'rate': 100
#         }]
#     )

#     # Lidar (RPLidar hoặc LD19)
#     lidar_node = Node(
#         package='rplidar_ros',
#         executable='rplidar_composition',
#         name='lidar',
#         output='screen',
#         parameters=[{'serial_port': '/dev/ttyUSB0', 'frame_id': 'lidar_link'}]
#     )

#     ekf_node = Node(
#         package='robot_localization',
#         executable='ekf_node',
#         name='ekf_filter_node',
#         output='screen',
#         parameters=[os.path.join(config_dir, 'ekf.yaml')]
#     )

#     ld = LaunchDescription()
#     ld.add_action(diffdrive_node)
#     ld.add_action(imu_node)
#     ld.add_action(lidar_node)
#     ld.add_action(ekf_node)

#     return ld
