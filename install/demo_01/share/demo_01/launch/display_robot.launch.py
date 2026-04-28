# launch/construction_bot.launch.py

import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node


def generate_launch_description():

    # 获取当前 package 路径
    demo_dir = os.path.join(
        os.path.expanduser('~'),
        'Construction_Robot/ros2_ws/src/01_demo'
    )

    world_file = os.path.join(demo_dir, 'worlds', '01construction_site.world')

    # 1. 启动 Gazebo
    gazebo = ExecuteProcess(
        cmd=[
            'bash', '-c',
            f'GZ_SIM_RESOURCE_PATH={demo_dir}:{demo_dir}/models:{demo_dir}/urdf '
            f'gz sim -r {world_file}'
        ],
        output='screen'
    )

    # 2. 启动 ros_gz_bridge（延迟3秒等 Gazebo 完全启动）
    bridge = TimerAction(
        period=3.0,
        actions=[
            Node(
                package='ros_gz_bridge',
                executable='parameter_bridge',
                arguments=[
                    '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
                    '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
                    '/scan/points@sensor_msgs/msg/PointCloud2[gz.msgs.PointCloudPacked',
                    '/model/my_robot/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
                ],
                output='screen'
            )
        ]
    )

    # 3. 启动 RViz2（延迟4秒）
    rviz = TimerAction(
        period=4.0,
        actions=[
            Node(
                package='rviz2',
                executable='rviz2',
                output='screen'
            )
        ]
    )

    # 4. 启动键盘控制（延迟5秒，需要在新终端里交互）
    teleop = TimerAction(
        period=5.0,
        actions=[
            ExecuteProcess(
                cmd=['bash', '-c',
                     'xterm -e "ros2 run teleop_twist_keyboard teleop_twist_keyboard"'],
                output='screen'
            )
        ]
    )

    return LaunchDescription([
        gazebo,
        bridge,
        rviz,
        teleop,
    ])