# ROS Installation Guide for Windows

Since ROS doesn't run natively on Windows, you have several options. **Windows Subsystem for Linux (WSL)** is the recommended approach.

---

## Option 1: Windows Subsystem for Linux (WSL) - RECOMMENDED ⭐

WSL lets you run Ubuntu Linux inside Windows. This is the easiest way to use ROS on Windows.

### Step 1: Install WSL2

**Windows 10/11:**

1. Open PowerShell as Administrator (Right-click → Run as Administrator)

2. Run this command:
   ```powershell
   wsl --install
   ```

3. Restart your computer when prompted

4. After restart, Ubuntu will launch automatically and ask you to create a username/password

**Alternative method (if `wsl --install` doesn't work):**
```powershell
# Enable WSL feature
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart

# Enable Virtual Machine feature
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

# Restart computer, then:
wsl --set-default-version 2
```

### Step 2: Install Ubuntu from Microsoft Store

1. Open Microsoft Store
2. Search for "Ubuntu 20.04" or "Ubuntu 22.04"
3. Click "Install"
4. Launch Ubuntu and set up username/password

### Step 3: Follow Ubuntu ROS Installation Guide

Now you have Ubuntu! Open Ubuntu (from Start Menu) and follow the ROS installation steps in `ROS_INSTALLATION_GUIDE.md`.

In the Ubuntu terminal:
```bash
# Check Ubuntu version
lsb_release -a

# Then install ROS following the Ubuntu guide
```

---

## Option 2: Docker (Alternative)

Use Docker to run ROS in a container.

### Prerequisites:
- Install Docker Desktop for Windows: https://www.docker.com/products/docker-desktop

### Run ROS Container:
```bash
docker run -it --rm osrf/ros:noetic-desktop-full
```

**Note:** This gives you a ROS environment but files don't persist between containers.

---

## Option 3: Virtual Machine (Alternative)

Install Ubuntu in a virtual machine (VMware/VirtualBox).

### Steps:
1. Download VirtualBox: https://www.virtualbox.org/
2. Download Ubuntu ISO: https://ubuntu.com/download/desktop
3. Create new VM and install Ubuntu
4. Follow ROS installation in Ubuntu VM

**Pros:** Full Linux experience
**Cons:** Slower than WSL, uses more resources

---

## Option 4: ROS2 on Windows (Native)

ROS2 has better Windows support than ROS1.

### Installation:
1. Download ROS2 from: https://docs.ros.org/en/humble/Installation/Windows-Install-Binary.html
2. **Note:** The nodes I created are for ROS1, not ROS2. They would need modification.

---

## Recommended: WSL2 + Ubuntu 20.04

**Why WSL2?**
- ✅ Fast (runs on real Linux kernel)
- ✅ Easy to install
- ✅ Access Windows files from Linux
- ✅ Full ROS support
- ✅ Most compatible with existing code

**Steps Summary:**

1. **Install WSL2:**
   ```powershell
   # In PowerShell (Admin)
   wsl --install
   ```

2. **Restart computer**

3. **Open Ubuntu** (from Start Menu)

4. **Install ROS in Ubuntu:**
   ```bash
   # In Ubuntu terminal, follow ROS installation guide
   sudo apt-get update
   sudo sh -c 'echo "deb http://packages.ros.org/ros/ubuntu $(lsb_release -sc) main" > /etc/apt/sources.list.d/ros-latest.list'
   # ... (continue with ROS installation steps)
   ```

---

## Accessing Windows Files from WSL

In Ubuntu (WSL), you can access Windows files:

```bash
# Windows C: drive is mounted at /mnt/c
cd /mnt/c/Users/YourUsername/Documents

# Access your project
cd /mnt/c/dev/Mini-Project-COEP/Raceline-Optimization-master/Raceline-Optimization-master
```

---

## Running ROS Nodes in WSL

After installing ROS in WSL Ubuntu:

1. **Open Ubuntu** (from Start Menu)

2. **Navigate to your project:**
   ```bash
   cd /mnt/c/dev/Mini-Project-COEP/Raceline-Optimization-master/Raceline-Optimization-master/ros_nodes
   ```

3. **Source ROS:**
   ```bash
   source /opt/ros/noetic/setup.bash
   ```

4. **Run nodes:**
   ```bash
   python3 path_planner/path_planner_node.py
   ```

---

## Troubleshooting WSL

### WSL not working?
```powershell
# Check WSL status
wsl --status

# List installed distributions
wsl --list --verbose

# Set default version to WSL2
wsl --set-default-version 2
```

### Can't access Windows files?
- Make sure you're using the correct path: `/mnt/c/Users/...`
- Check Windows file permissions

### ROS commands not working in WSL?
- Make sure ROS is sourced: `source /opt/ros/noetic/setup.bash`
- Add to ~/.bashrc: `echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc`

---

## Alternative: Edit Code on Windows, Run on WSL

You can:
- **Edit code** in Windows (VS Code, etc.) - files are accessible from WSL
- **Run code** in WSL Ubuntu terminal
- **Best of both worlds!**

### VS Code with WSL Extension:

1. Install VS Code: https://code.visualstudio.com/
2. Install "Remote - WSL" extension
3. Open folder in WSL: `code .` (in WSL terminal)
4. Edit and debug in Windows, but code runs in Linux!

---

## Summary for Windows Users

**Easiest path:**
1. Install WSL2: `wsl --install` (in PowerShell Admin)
2. Restart computer
3. Open Ubuntu
4. Install ROS (follow Ubuntu guide)
5. Use WSL Ubuntu terminal to run ROS nodes

**File locations:**
- Windows: `C:\dev\Mini-Project-COEP\...`
- WSL: `/mnt/c/dev/Mini-Project-COEP/...`

**That's it!** You'll have a full Linux environment running ROS inside Windows.
