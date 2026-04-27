import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/siyuanzhang/Construction_Robot/ros2_ws/install/lidar_perception'
