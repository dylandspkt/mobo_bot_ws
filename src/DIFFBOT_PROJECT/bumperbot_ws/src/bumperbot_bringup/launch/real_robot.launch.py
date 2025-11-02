# from launch import LaunchDescription
# from launch_ros.actions import Node
# from ament_index_python.packages import get_package_share_directory

# from launch import LaunchDescription
# from launch.substitutions import LaunchConfiguration
# from launch.actions import DeclareLaunchArgument
# from launch_ros.actions import Node

# from launch.actions import IncludeLaunchDescription
# from launch.launch_description_sources import PythonLaunchDescriptionSource

# import xacro
# import os

# def generate_launch_description():
#     package_name = 'bumperbot_bringup'

#     hardware_interface = IncludeLaunchDescription(
#         os.path.join(
#             get_package_share_directory("bumperbot_bringup"),
#             "launch",
#             "hardware_interface.launch.py"
#         ),
#     )   
    
#     laser_driver = Node(
#             package="rplidar_ros",
#             executable="rplidar_node",
#             name="rplidar_node",
#             parameters=[os.path.join(
#                 get_package_share_directory("bumperbot_bringup"),
#                 "config",
#                 "rplidar_c1.yaml"
#             )],
#             output="screen"
#     )     

#     fake_odom = Node(
#         package='tf2_ros',
#         executable='static_transform_publisher',
#         name='static_transform_publisher',
#         output='screen',
#         arguments=['0', '0', '0', '0', '0', '0', 'odom', 'base_footprint']
#     )  

#     twist_mux_params = os.path.join(get_package_share_directory(package_name),'config','twist_mux.yaml')
#     twist_mux = Node(
#             package="twist_mux",
#             executable="twist_mux",
#             parameters=[twist_mux_params],
#             remappings=[('/cmd_vel_out','/diff_cont/cmd_vel_unstamped')]
#     )
    
#     diff_drive_spawner = Node(
#         package="controller_manager",
#         executable="spawner",
#         arguments=["diff_cont"],
#     )
    
#     joint_broad_spawner = Node(
#         package="controller_manager",
#         executable="spawner",
#         arguments=["joint_broad"],
#     )

#     # joystick = IncludeLaunchDescription(
#     #         PythonLaunchDescriptionSource([os.path.join(
#     #             get_package_share_directory(package_name),'launch','joystick.control.launch.py'
#     #         )])
#     # )

#     return LaunchDescription([    
#     hardware_interface,
#     fake_odom,
#     laser_driver,
#     #twist_mux,
#     diff_drive_spawner,
#     joint_broad_spawner,
#     #joystick,
#     ])


##########################


# from launch import LaunchDescription
# from launch_ros.actions import Node
# from ament_index_python.packages import get_package_share_directory

# from launch import LaunchDescription
# from launch.substitutions import LaunchConfiguration
# from launch.actions import DeclareLaunchArgument
# #from launch_ros.actions import Node

# from launch.actions import IncludeLaunchDescription
# from launch.launch_description_sources import PythonLaunchDescriptionSource

# import xacro
# import os

# def generate_launch_description():
#     package_name = 'bumperbot_bringup'

#     # hardware_interface = IncludeLaunchDescription(
#     #     os.path.join(
#     #         get_package_share_directory("bumperbot_bringup"),
#     #         "launch",
#     #         "hardware_interface.launch.py"
#     #     ),
#     # )   

#     hardware_interface = IncludeLaunchDescription(
#         PythonLaunchDescriptionSource(
#             os.path.join(
#             get_package_share_directory("bumperbot_bringup"),
#             "launch",
#             "hardware_interface.launch.py"
#             )
#         )
#     )
    
#     laser_driver = Node(
#             package="rplidar_ros",
#             executable="rplidar_node",
#             name="rplidar_node",
#             parameters=[os.path.join(
#                 get_package_share_directory("bumperbot_bringup"),
#                 "config",
#                 "rplidar_c1.yaml"
#             )],
#             output="screen"
#     )     

#     fake_odom = Node(
#         package='tf2_ros',
#         executable='static_transform_publisher',
#         name='static_transform_publisher',
#         output='screen',
#         arguments=['0', '0', '0', '0', '0', '0', 'odom', 'base_footprint']
#     )  

#     #twist_mux_params = os.path.join(get_package_share_directory(package_name),'config','twist_mux.yaml')
#     twist_mux_params = os.path.join(
#         get_package_share_directory(package_name),
#         'config',
#         'twist_mux.yaml'
#     )
#     twist_mux = Node(
#             package="twist_mux",
#             executable="twist_mux",
#             parameters=[twist_mux_params],
#             remappings=[('/cmd_vel_out','/diff_cont/cmd_vel_unstamped')]
#     )
    
#     diff_drive_spawner = Node(
#         package="controller_manager",
#         executable="spawner",
#         arguments=["diff_cont"],
#     )
    
#     joint_broad_spawner = Node(
#         package="controller_manager",
#         executable="spawner",
#         arguments=["joint_broad"],
#     )

#     # joystick = IncludeLaunchDescription(
#     #         PythonLaunchDescriptionSource([os.path.join(
#     #             get_package_share_directory(package_name),'launch','joystick.control.launch.py'
#     #         )])
#     # )
#     joystick = IncludeLaunchDescription(
#         PythonLaunchDescriptionSource(
#             os.path.join(
#             get_package_share_directory(package_name),
#             'launch',
#             'joystick.control.launch.py'
#             )
#         )
#     )


#     return LaunchDescription([    
#     hardware_interface,
#     fake_odom,
#     laser_driver,
#     twist_mux,
#     diff_drive_spawner,
#     joint_broad_spawner,
#     joystick,
#     ])

##########

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

import os

def generate_launch_description():
    package_name = 'bumperbot_bringup'

    # Hardware interface
    hardware_interface = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory(package_name),
                'launch',
                'hardware_interface.launch.py'
            )
        )
    )

    # Lidar driver
    laser_driver = Node(
        package='rplidar_ros',
        executable='rplidar_node',
        name='rplidar_node',
        parameters=[os.path.join(
            get_package_share_directory(package_name),
            'config',
            'rplidar_c1.yaml'
        )],
        output='screen'
    )

    # Static transform
    fake_odom = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_transform_publisher',
        output='screen',
        arguments=['0', '0', '0', '0', '0', '0', 'odom', 'base_footprint']
    )

    # Twist mux
    twist_mux = Node(
        package='twist_mux',
        executable='twist_mux',
        parameters=[os.path.join(
            get_package_share_directory(package_name),
            'config',
            'twist_mux.yaml'
        )],
        remappings=[('/cmd_vel_out', '/diff_cont/cmd_vel_unstamped')],
        output='screen'
    )

    # Controllers
    diff_drive_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['diff_cont'],
    )

    joint_broad_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_broad'],
    )

    # Joystick
    joystick = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory(package_name),
                'launch',
                'joystick.control.launch.py'
            )
        )
    )

    return LaunchDescription([
        hardware_interface,
        laser_driver,
        fake_odom,
        twist_mux,
        diff_drive_spawner,
        joint_broad_spawner,
        joystick
    ])
