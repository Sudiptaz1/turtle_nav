# turtle_nav (ROS 2 Humble)
Waypoint navigation in `turtlesim` using a **custom Action**, **TF2**, **parameters**, **services**, and a **launch** file — plus a minimal **pytest**.

## Quick start
```bash
# Create workspace
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
# drop this package folder into src, then:
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash

# Launch everything
ros2 launch turtle_nav bringup.launch.py

# Tweak params live
ros2 param set /turtle_nav/goto_action_server kp_lin 2.0
ros2 param set /turtle_nav/goto_action_server kp_ang 6.0
```
