# Troubleshooting Guide

## "Command not found" Errors

### Issue: `pip` or `pip3` command not found

**Solution:**

1. **Check if pip is installed:**
   ```bash
   python3 --version
   python3 -m pip --version
   ```

2. **Install pip if missing:**
   ```bash
   # On Ubuntu/Debian:
   sudo apt-get update
   sudo apt-get install python3-pip
   
   # On Windows (if Python is installed):
   python -m ensurepip --upgrade
   ```

3. **Use python3 -m pip instead:**
   ```bash
   # Instead of: pip install numpy
   python3 -m pip install numpy pandas
   
   # Or use pip3:
   pip3 install numpy pandas
   ```

4. **On Windows:**
   ```cmd
   py -m pip install numpy pandas
   ```

---

### Issue: `rosrun` or ROS commands not found

**Solution:**

1. **Check if ROS is installed:**
   ```bash
   printenv | grep ROS
   ```

2. **Source ROS setup:**
   ```bash
   # For ROS Noetic:
   source /opt/ros/noetic/setup.bash
   
   # For ROS Melodic:
   source /opt/ros/melodic/setup.bash
   ```

3. **Make permanent (add to ~/.bashrc):**
   ```bash
   echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc
   source ~/.bashrc
   ```

4. **Install ROS if not installed:**
   - Follow: http://wiki.ros.org/Installation
   - For Ubuntu: http://wiki.ros.org/noetic/Installation/Ubuntu

---

### Issue: `python3` command not found

**Solution:**

1. **Check Python version:**
   ```bash
   python --version
   python3 --version
   ```

2. **Install Python 3:**
   ```bash
   # Ubuntu/Debian:
   sudo apt-get update
   sudo apt-get install python3
   
   # Or check what's available:
   which python3
   ```

3. **Use `python` instead (if python3 not available):**
   ```bash
   python --version  # Should be Python 3.x
   python -m pip install numpy pandas
   ```

---

### Issue: Node scripts not executable

**Solution:**

1. **Make scripts executable:**
   ```bash
   chmod +x ros_nodes/path_planner/path_planner_node.py
   chmod +x ros_nodes/controller/pure_pursuit_controller_node.py
   ```

2. **Run with python3 explicitly:**
   ```bash
   python3 ros_nodes/path_planner/path_planner_node.py
   python3 ros_nodes/controller/pure_pursuit_controller_node.py
   ```

---

### Issue: "No module named 'rospy'"

**Solution:**

1. **Check if ROS is sourced:**
   ```bash
   echo $ROS_DISTRO
   ```

2. **Source ROS setup:**
   ```bash
   source /opt/ros/noetic/setup.bash  # Replace 'noetic' with your distro
   ```

3. **Install ROS packages:**
   ```bash
   sudo apt-get install ros-noetic-ros-core  # Replace 'noetic' with your distro
   ```

4. **Test rospy:**
   ```bash
   python3 -c "import rospy; print('rospy works!')"
   ```

---

### Issue: "No module named 'numpy'"

**Solution:**

1. **Install numpy:**
   ```bash
   python3 -m pip install numpy
   # Or:
   pip3 install numpy
   ```

2. **Check if installed:**
   ```bash
   python3 -c "import numpy; print('numpy works!')"
   ```

3. **If permission errors, use --user:**
   ```bash
   python3 -m pip install --user numpy pandas
   ```

---

### Issue: "No module named 'pandas'"

**Solution:**

1. **Install pandas:**
   ```bash
   python3 -m pip install pandas
   # Or:
   pip3 install pandas
   ```

2. **Check if installed:**
   ```bash
   python3 -c "import pandas; print('pandas works!')"
   ```

---

## Platform-Specific Instructions

### Windows

**Python packages:**
```cmd
# Use py launcher:
py -m pip install numpy pandas

# Or if Python is in PATH:
python -m pip install numpy pandas
```

**ROS on Windows:**
- Use Windows Subsystem for Linux (WSL)
- Or use ROS2 (native Windows support)
- Follow: https://docs.ros.org/en/humble/Installation/Windows.html

---

### Linux (Ubuntu/Debian)

**All in one installation:**
```bash
# Update package list
sudo apt-get update

# Install Python 3 and pip
sudo apt-get install python3 python3-pip

# Install Python packages
python3 -m pip install --user numpy pandas

# Install ROS (if not installed)
# Follow: http://wiki.ros.org/noetic/Installation/Ubuntu

# Source ROS
source /opt/ros/noetic/setup.bash  # Replace with your distro
```

---

### macOS

**Python packages:**
```bash
# Using Homebrew Python:
brew install python3
pip3 install numpy pandas

# Or system Python:
python3 -m pip install --user numpy pandas
```

**ROS on macOS:**
- Use Docker or VM
- Or use ROS2 (better macOS support)
- Follow: https://docs.ros.org/en/humble/Installation/macOS-Install-Binary.html

---

## Quick Test Commands

Test all dependencies:

```bash
# Test Python
python3 --version

# Test pip
python3 -m pip --version

# Test ROS
echo $ROS_DISTRO

# Test Python libraries
python3 -c "import numpy, pandas; print('NumPy:', numpy.__version__, 'Pandas:', pandas.__version__)"

# Test ROS libraries
python3 -c "import rospy; from geometry_msgs.msg import PoseStamped; print('ROS libraries OK')"
```

---

## Common Error Messages and Solutions

### Error: "Command 'pip' not found"
**Solution:** Use `python3 -m pip` instead

### Error: "Could not find a version that satisfies the requirement"
**Solution:** 
- Update pip: `python3 -m pip install --upgrade pip`
- Check internet connection

### Error: "Permission denied"
**Solution:** 
- Use `--user` flag: `python3 -m pip install --user numpy`
- Or use `sudo` (not recommended): `sudo pip3 install numpy`

### Error: "ROS_DISTRO is not set"
**Solution:** 
- Source ROS: `source /opt/ros/noetic/setup.bash`
- Add to ~/.bashrc to make permanent

### Error: "No such file or directory" when running scripts
**Solution:**
- Check file paths are correct
- Make scripts executable: `chmod +x script.py`
- Run from correct directory

---

## Still Having Issues?

1. **Check your system:**
   - What OS are you using? (Windows/Linux/macOS)
   - What Python version? (`python3 --version`)
   - Is ROS installed? (`echo $ROS_DISTRO`)

2. **Provide more details:**
   - Exact command you ran
   - Exact error message
   - Your operating system

3. **Alternative installation methods:**
   - Use virtual environment
   - Use conda instead of pip
   - Use Docker container with ROS pre-installed
