import rclpy
from rclpy.node import Node

from etsi_its_mcm_thi_prima_msgs.msg import MapMsg
from etsi_its_mcm_thi_prima_msgs.msg import GpsCoordinate


class MapMsgPublisher(Node):

    def __init__(self):
        super().__init__("map_msg_publisher")

        self.publisher = self.create_publisher(
            MapMsg,
            "/mcm_received/out",
            10
        )

        self.timer = self.create_timer(1.0, self.publish_map_msg)

    def publish_map_msg(self):
        msg = MapMsg()

        msg.id = 1
        msg.type = "VEHICLE"
        msg.lat = 48.773690*1e7
        msg.lon = 11.432248*1e7

        # Add a trajectory point
        coord1 = GpsCoordinate()
        coord1.lat = 48.773700*1e7
        coord1.lon = 11.432300*1e7
    
        msg.coordinates.append(coord1)

        self.get_logger().info(
            f"Publishing MapMsg: id={msg.id}, type={msg.type}, lat={msg.lat}, lon={msg.lon}"
        )

        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = MapMsgPublisher()
    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
