# Installation Guide - Required Libraries

This document lists all required libraries and dependencies for the ROS nodes.

## Python Libraries (via pip)

Install using pip:

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
pip install numpy>=1.18.1
pip install pandas>=1.0.0
```

### Required Python Packages:

1. **numpy** (>= 1.18.1)
   - Purpose: Numerical computations, array operations
   - Used in: Both path_planner_node.py and pure_pursuit_controller_node.py
   - Install: `pip install numpy`

2. **pandas** (>= 1.0.0)
   - Purpose: Loading and reading CSV files (trajectory data)
   - Used in: path_planner_node.py only
   - Install: `pip install pandas`

3. **matplotlib** (>= 3.3.1) - OPTIONAL
   - Purpose: Plotting and visualization (for debugging)
   - Used in: Not required for runtime, optional for development
   - Install: `pip install matplotlib`

## ROS Packages (via apt/ROS package manager)

**IMPORTANT**: ROS packages must be installed via the ROS package manager, NOT via pip.

### Required ROS Packages:

1. **rospy** (Python ROS client library)
   - Package: `ros-<distro>-ros-core` or `ros-<distro>-rospy`
   - Purpose: Core ROS Python functionality
   - Install: `sudo apt-get install ros-<distro>-ros-core`
   - Example: `sudo apt-get install ros-noetic-ros-core`

2. **tf** (Transform library)
   - Package: `ros-<distro>-tf` or `ros-<distro>-python-tf2`
   - Purpose: Quaternion/euler angle conversions
   - Install: `sudo apt-get install ros-<distro>-tf`
   - Example: `sudo apt-get install ros-noetic-tf`

3. **geometry_msgs** (ROS message types)
   - Package: `ros-<distro>-geometry-msgs`
   - Purpose: PoseStamped, Point, Quaternion message types
   - Install: `sudo apt-get install ros-<distro>-geometry-msgs`
   - Example: `sudo apt-get install ros-noetic-geometry-msgs`

4. **std_msgs** (ROS standard messages)
   - Package: `ros-<distro>-std-msgs`
   - Purpose: Float64, Header, etc.
   - Install: `sudo apt-get install ros-<distro>-std-msgs`
   - Example: `sudo apt-get install ros-noetic-std-msgs`

### Installation by ROS Distribution:

#### ROS Noetic (Ubuntu 20.04):
```bash
sudo apt-get update
sudo apt-get install ros-noetic-ros-core
sudo apt-get install ros-noetic-tf
sudo apt-get install ros-noetic-geometry-msgs
sudo apt-get install ros-noetic-std-msgs
```

#### ROS Melodic (Ubuntu 18.04):
```bash
sudo apt-get update
sudo apt-get install ros-melodic-ros-core
sudo apt-get install ros-melodic-tf
sudo apt-get install ros-melodic-geometry-msgs
sudo apt-get install ros-melodic-std-msgs
```

#### ROS Kinetic (Ubuntu 16.04):
```bash
sudo apt-get update
sudo apt-get install ros-kinetic-ros-core
sudo apt-get install ros-kinetic-tf
sudo apt-get install ros-kinetic-geometry-msgs
sudo apt-get install ros-kinetic-std-msgs
```

## Complete Installation Steps

### Step 1: Install ROS (if not already installed)

Follow ROS installation guide: http://wiki.ros.org/Installation

### Step 2: Source ROS Setup

```bash
# For ROS Noetic
source /opt/ros/noetic/setup.bash

# For ROS Melodic
source /opt/ros/melodic/setup.bash
```

Add to `~/.bashrc` to make permanent:
```bash
echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc
```

### Step 3: Install ROS Packages

```bash
# Replace 'noetic' with your ROS distribution
sudo apt-get install ros-noetic-ros-core ros-noetic-tf ros-noetic-geometry-msgs ros-noetic-std-msgs
```

### Step 4: Install Python Libraries

```bash
# Using pip
pip install numpy pandas

# Or using pip3
pip3 install numpy pandas

# Or from requirements.txt
pip install -r requirements.txt
```

### Step 5: Verify Installation

Test Python imports:
```bash
python3 -c "import rospy; import numpy; import pandas; import tf.transformations; print('All packages installed!')"
```

## Library Usage Breakdown

### path_planner_node.py:

**Python Libraries:**
- `rospy` - ROS node initialization, publishers, subscribers
- `numpy` - Array operations, distance calculations
- `pandas` - Reading CSV trajectory files
- `os` - File path operations (Python standard library)

**ROS Packages:**
- `geometry_msgs/PoseStamped` - Vehicle pose and waypoint messages
- `std_msgs/Float64` - Lookahead distance message
- `std_msgs/Header` - Message headers
- `tf.transformations` - Quaternion to euler conversions

### pure_pursuit_controller_node.py:

**Python Libraries:**
- `rospy` - ROS node initialization, publishers, subscribers, timers
- `numpy` - Math operations (arctan2, sin, cos, clip)

**ROS Packages:**
- `geometry_msgs/PoseStamped` - Vehicle pose and waypoint messages
- `std_msgs/Float64` - Control commands (steering, throttle, speed)
- `tf.transformations` - Quaternion to euler conversions

## Troubleshooting

### "No module named 'rospy'"
- ROS is not installed or not sourced
- Solution: Install ROS and source setup.bash

### "No module named 'numpy'"
- numpy not installed in Python environment
- Solution: `pip install numpy`

### "No module named 'pandas'"
- pandas not installed
- Solution: `pip install pandas`

### "No module named 'tf'"
- ROS tf package not installed
- Solution: `sudo apt-get install ros-<distro>-tf`

### Import errors with tf.transformations
- Use: `from tf.transformations import euler_from_quaternion, quaternion_from_euler`
- If using ROS2, use tf2 instead of tf

## Python Version Requirements

- Python 3.6 or higher
- ROS Noetic: Python 3.8
- ROS Melodic: Python 2.7 or Python 3.6
- ROS Kinetic: Python 2.7

## Virtual Environment (Recommended)

If using virtual environment:

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python libraries
pip install numpy pandas

# Note: ROS packages are system-wide and don't need to be installed in venv
```

## Summary of All Required Libraries

### Python Packages (pip install):
1. numpy
2. pandas
3. matplotlib (optional, for debugging)

### ROS Packages (apt-get install):
1. ros-<distro>-ros-core (provides rospy)
2. ros-<distro>-tf (provides tf.transformations)
3. ros-<distro>-geometry-msgs (provides geometry_msgs)
4. ros-<distro>-std-msgs (provides std_msgs)

### Python Standard Library (no installation needed):
1. os
2. math (used via numpy)
