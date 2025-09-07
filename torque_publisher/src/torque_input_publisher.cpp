#include <chrono>
#include <rclcpp/rclcpp.hpp>
#include <geometry_msgs/msg/vector3.hpp>

using namespace std::chrono_literals;

class TorqueInputPublisher : public rclcpp::Node
{
public:
  TorqueInputPublisher()
  : Node("torque_input_publisher")
  {
    publisher_ = this->create_publisher<geometry_msgs::msg::Vector3>("/gnc/thr_torque_cmd", 10);
    timer_ = this->create_wall_timer(1000ms, std::bind(&TorqueInputPublisher::timer_callback, this));
  }

private:
  void timer_callback()
  {
    auto msg = geometry_msgs::msg::Vector3();
    msg.x = 0.0;
    msg.y = 0.0;
    msg.z = 0.0;
    publisher_->publish(msg);
    RCLCPP_INFO(this->get_logger(), "Published torque: [%.3f, %.3f, %.3f]", msg.x, msg.y, msg.z);
  }

  rclcpp::Publisher<geometry_msgs::msg::Vector3>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<TorqueInputPublisher>());
  rclcpp::shutdown();
  return 0;
}

