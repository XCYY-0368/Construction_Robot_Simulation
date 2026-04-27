import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class LidarEcho(Node):
    def __init__(self):
        super().__init__('lidar_echo')
        # 订阅名为 '/scan' 的雷达话题，这是 ROS 2 的标准雷达频道
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.listener_callback,
            10)
        self.get_logger().info('雷达监听节点已启动，正在等待扫描数据...')

    def listener_callback(self, msg):
        # 此时雷达扫了一圈，数据都在 msg 里
        # 我们取数组中间那个值，通常代表正前方
        if len(msg.ranges) > 0:
            mid_index = len(msg.ranges) // 2
            distance = msg.ranges[mid_index]
            
            # 这里的距离单位是“米”
            self.get_logger().info(f'前方障碍物距离: {distance:.2f} 米')

def main(args=None):
    rclpy.init(args=args)
    node = LidarEcho()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()