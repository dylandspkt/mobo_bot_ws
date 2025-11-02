from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    imu_node = Node(
        package='ros2_imu_mpu9250',
        executable='mpu9250_node',
        name='mpu9250',
        output='screen',
        parameters=[{
            'frame_id': 'imu_link',
            'i2c_bus': 1,           # bus I2C 1 trên Raspberry Pi
            'i2c_address': 0x68,    # địa chỉ MPU9250
            'rate': 100,            # Hz
        }]
    )

    return LaunchDescription([imu_node])
