# Complete ROS Installation Guide for Beginners

This guide will walk you through installing ROS from scratch on Ubuntu.

## Step 1: Check Your Ubuntu Version

First, check which Ubuntu version you have:

```bash
lsb_release -a
```

**Important:** 
- **Ubuntu 20.04** → Install **ROS Noetic**
- **Ubuntu 18.04** → Install **ROS Melodic**
- **Ubuntu 16.04** → Install **ROS Kinetic** (old, not recommended)

This guide uses **ROS Noetic** (for Ubuntu 20.04). If you have a different version, replace "noetic" with "melodic" or "kinetic".

---

## Step 2: Enable Ubuntu Repositories

Make sure your computer can download software from the internet:

```bash
sudo apt-get update
```

---

## Step 3: Add ROS Software Sources

Tell your computer where to find ROS packages:

```bash
sudo sh -c 'echo "deb http://packages.ros.org/ros/ubuntu $(lsb_release -sc) main" > /etc/apt/sources.list.d/ros-latest.list'
```

This creates a file that tells apt where to find ROS.

---

## Step 4: Set Up Keys (Security)

Add the ROS security key so your computer trusts ROS packages:

```bash
sudo apt-key adv --keyserver 'hkp://keyserver.ubuntu.com:80' --recv-key C1CF6E31E6BADE8868B172B4F42ED6FBAB17C654
```

If this doesn't work, try:
```bash
curl -s https://raw.githubusercontent.com/ros/rosdistro/master/ros.asc | sudo apt-key add -
```

---

## Step 5: Update Package List Again

Now that we've added ROS sources, update again:

```bash
sudo apt-get update
```

---

## Step 6: Install ROS Desktop Full (Complete Installation)

Install the full ROS system (this takes 15-30 minutes):

```bash
sudo apt-get install ros-noetic-desktop-full
```

**What this installs:**
- ROS core (rospy, roscpp, etc.)
- All message types (std_msgs, geometry_msgs, etc.)
- Visualization tools
- Simulation tools
- Everything you need!

**Alternative (if you want minimal installation):**
```bash
sudo apt-get install ros-noetic-ros-base
```

---

## Step 7: Initialize rosdep (Package Dependency Tool)

rosdep helps install dependencies for ROS packages:

```bash
sudo rosdep init
rosdep update
```

**Note:** If you get "permission denied" on `rosdep init`, use `sudo`. The `rosdep update` doesn't need sudo.

---

## Step 8: Set Up Your Environment (Make ROS Available)

Add ROS to your shell so it's available every time you open a terminal:

```bash
echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

**What this does:**
- Adds ROS commands to your PATH
- Makes ROS available in every new terminal

---

## Step 9: Install Dependencies for Building ROS Packages

Install tools needed to build ROS packages:

```bash
sudo apt-get install python3-rosinstall python3-rosinstall-generator python3-wstool build-essential
```

---

## Step 10: Verify Installation

Test if ROS is installed correctly:

```bash
# Check ROS environment variable
printenv | grep ROS

# Should show:
# ROS_DISTRO=noetic
# ROS_ETC_DIR=/opt/ros/noetic/etc/ros
# ROS_ROOT=/opt/ros/noetic/share/ros

# Test ROS commands
rosversion -d
# Should output: noetic

# Test Python ROS library
python3 -c "import rospy; print('ROS works!')"
# Should output: ROS works!
```

---

## Step 11: Install Additional Packages for Our Nodes

Install the specific packages we need:

```bash
sudo apt-get install ros-noetic-tf
sudo apt-get install ros-noetic-geometry-msgs
sudo apt-get install ros-noetic-std-msgs
```

**Note:** These are likely already installed with `ros-noetic-desktop-full`, but install them anyway to be sure.

---

## Step 12: Install Python Libraries

Install the Python packages we need:

```bash
# Install numpy and pandas
python3 -m pip install --user numpy pandas

# Or using pip3:
pip3 install --user numpy pandas
```

---

## Complete Installation Checklist

✅ Ubuntu 20.04 (or 18.04/16.04)
✅ `sudo apt-get update` completed
✅ ROS sources added
✅ ROS keys added
✅ `sudo apt-get update` again
✅ `sudo apt-get install ros-noetic-desktop-full` completed
✅ `sudo rosdep init` completed
✅ `rosdep update` completed
✅ `source /opt/ros/noetic/setup.bash` added to ~/.bashrc
✅ `sudo apt-get install python3-rosinstall...` completed
✅ ROS verification commands work
✅ Additional ROS packages installed (tf, geometry-msgs, std-msgs)
✅ Python packages installed (numpy, pandas)

---

## Troubleshooting

### Issue: "Command not found: rosversion"

**Solution:** Source ROS in current terminal:
```bash
source /opt/ros/noetic/setup.bash
```

Then test again.

---

### Issue: "E: Unable to locate package ros-noetic-desktop-full"

**Possible causes:**
1. Wrong Ubuntu version (check with `lsb_release -a`)
2. ROS sources not added correctly (go back to Step 3)
3. Keys not added (go back to Step 4)
4. `sudo apt-get update` not run (go back to Step 5)

**Fix:**
```bash
# Re-check Ubuntu version
lsb_release -a

# Re-add ROS sources
sudo sh -c 'echo "deb http://packages.ros.org/ros/ubuntu $(lsb_release -sc) main" > /etc/apt/sources.list.d/ros-latest.list'

# Re-add keys
sudo apt-key adv --keyserver 'hkp://keyserver.ubuntu.com:80' --recv-key C1CF6E31E6BADE8868B172B4F42ED6FBAB17C654

# Update again
sudo apt-get update

# Try install again
sudo apt-get install ros-noetic-desktop-full
```

---

### Issue: "sudo rosdep init" fails

**Error:** "rosdep already initialized"

**Solution:** This is fine! It means rosdep is already set up. Continue to `rosdep update`.

---

### Issue: "Permission denied" errors

**Solution:** Make sure you're using `sudo` for system-wide commands:
```bash
sudo apt-get install ...
sudo rosdep init
```

**Don't use sudo for:**
```bash
rosdep update  # No sudo needed
source ~/.bashrc  # No sudo needed
```

---

### Issue: ROS commands don't work in new terminal

**Solution:** ROS setup wasn't added to ~/.bashrc, or you need to source it:

```bash
# Add to ~/.bashrc
echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc

# Source it in current terminal
source ~/.bashrc

# Open a new terminal and test
```

---

## Testing Your Installation

After installation, run these tests:

### Test 1: Check ROS version
```bash
rosversion -d
```
**Expected:** `noetic` (or melodic/kinetic)

### Test 2: Check ROS environment
```bash
echo $ROS_DISTRO
```
**Expected:** `noetic` (or melodic/kinetic)

### Test 3: Test Python ROS import
```bash
python3 -c "import rospy; print('rospy works!')"
```
**Expected:** `rospy works!`

### Test 4: Test message imports
```bash
python3 -c "from geometry_msgs.msg import PoseStamped; from std_msgs.msg import Float64; print('Messages work!')"
```
**Expected:** `Messages work!`

### Test 5: Test tf import
```bash
python3 -c "from tf.transformations import euler_from_quaternion; print('tf works!')"
```
**Expected:** `tf works!`

---

## What You Should See After Installation

**ROS installation location:**
```bash
ls /opt/ros/noetic/
```

Should show folders like:
- `lib` (ROS libraries)
- `share` (ROS packages)
- `etc` (ROS configuration)
- `bin` (ROS executables)

**ROS source file:**
```bash
ls /opt/ros/noetic/setup.bash
```

Should exist and be executable.

---

## Alternative: ROS Installation Script (Automated)

If you want a one-command installation, use this script:

```bash
# For Ubuntu 20.04 (ROS Noetic)
curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key | sudo apt-key add -
sudo sh -c 'echo "deb http://packages.ros.org/ros/ubuntu $(lsb_release -sc) main" > /etc/apt/sources.list.d/ros-latest.list'
sudo apt-get update
sudo apt-get install -y ros-noetic-desktop-full
sudo rosdep init
rosdep update
echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc
source ~/.bashrc
sudo apt-get install -y python3-rosinstall python3-rosinstall-generator python3-wstool build-essential
```

**Warning:** This runs many commands at once. If anything fails, go back to step-by-step installation.

---

## Next Steps After Installation

1. **Test ROS works:**
   ```bash
   roscore
   ```
   Press Ctrl+C to stop it. If it runs, ROS is working!

2. **Install Python packages for our nodes:**
   ```bash
   python3 -m pip install --user numpy pandas
   ```

3. **Ready to use the ROS nodes!**

---

## Still Need Help?

1. **Check ROS wiki:** http://wiki.ros.org/noetic/Installation/Ubuntu
2. **Check your Ubuntu version:** `lsb_release -a`
3. **Check internet connection:** `ping google.com`
4. **Check for errors:** Look for error messages in red when running commands

## Summary

**The 3 most important steps:**
1. Install ROS: `sudo apt-get install ros-noetic-desktop-full`
2. Source ROS: `source /opt/ros/noetic/setup.bash` (add to ~/.bashrc)
3. Install Python packages: `python3 -m pip install --user numpy pandas`

That's it! You should now have ROS fully installed and ready to use.
