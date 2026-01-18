#!/usr/bin/env python3
"""
Path Planner Node for F1TENTH Racing

This node loads a pre-computed racing trajectory from CSV and selects
the appropriate target waypoint based on the current vehicle pose.

Author: Generated for Raceline Optimization Repository
"""

import rospy
import numpy as np
import pandas as pd
import os
from geometry_msgs.msg import PoseStamped, Point
from std_msgs.msg import Float64, Header
from tf.transformations import euler_from_quaternion


class PathPlannerNode:
    """Path Planner Node that selects waypoints from pre-computed trajectory."""
    
    def __init__(self):
        """Initialize the path planner node."""
        
        # ROS parameters
        trajectory_file = rospy.get_param('~trajectory_file', 
                                         os.path.join(os.path.dirname(__file__), 
                                                     '../trajectories/traj_race_cl.csv'))
        lookahead_distance = rospy.get_param('~lookahead_distance', 2.0)  # meters
        
        # Load trajectory from CSV
        self.trajectory = self.load_trajectory(trajectory_file)
        self.lookahead_distance = lookahead_distance
        
        rospy.loginfo(f"Path Planner: Loaded trajectory with {len(self.trajectory)} points")
        rospy.loginfo(f"Path Planner: Lookahead distance = {lookahead_distance} m")
        
        # ROS subscribers
        self.pose_sub = rospy.Subscriber('/localization/pose', 
                                        PoseStamped, 
                                        self.pose_callback,
                                        queue_size=1)
        
        # ROS publishers
        self.waypoint_pub = rospy.Publisher('/path_planner/waypoint', 
                                           PoseStamped, 
                                           queue_size=1)
        self.lookahead_pub = rospy.Publisher('/path_planner/lookahead_distance', 
                                            Float64, 
                                            queue_size=1)
        
        # Current state
        self.current_pose = None
        self.current_idx = 0
        
    def load_trajectory(self, file_path):
        """
        Load trajectory from CSV file.
        
        Expected format: s_m, x_m, y_m, psi_rad, kappa_radpm, vx_mps, ax_mps2
        
        Args:
            file_path: Path to trajectory CSV file
            
        Returns:
            numpy array with trajectory data [x, y, psi, vx, ...]
        """
        try:
            # Read CSV file
            df = pd.read_csv(file_path, comment='#')
            
            # Extract trajectory points (x, y, psi, vx)
            trajectory = df[['x_m', 'y_m', 'psi_rad', 'vx_mps']].values
            
            rospy.loginfo(f"Path Planner: Successfully loaded trajectory from {file_path}")
            return trajectory
            
        except Exception as e:
            rospy.logerr(f"Path Planner: Error loading trajectory from {file_path}: {e}")
            rospy.signal_shutdown("Failed to load trajectory")
            return None
    
    def pose_callback(self, msg):
        """
        Callback function for vehicle pose updates.
        
        Args:
            msg: geometry_msgs/PoseStamped message
        """
        self.current_pose = msg
        
        # Extract position and orientation
        x = msg.pose.position.x
        y = msg.pose.position.y
        
        # Convert quaternion to euler angles (yaw)
        quaternion = (
            msg.pose.orientation.x,
            msg.pose.orientation.y,
            msg.pose.orientation.z,
            msg.pose.orientation.w
        )
        _, _, yaw = euler_from_quaternion(quaternion)
        
        # Find closest point on trajectory
        closest_idx = self.find_closest_point(x, y)
        
        # Find target waypoint using lookahead distance
        target_idx = self.find_lookahead_point(closest_idx)
        
        # Publish target waypoint
        self.publish_waypoint(target_idx)
        
        # Update current index
        self.current_idx = closest_idx
    
    def find_closest_point(self, x, y):
        """
        Find the closest point on the trajectory to the current position.
        
        Args:
            x: Current x position
            y: Current y position
            
        Returns:
            Index of closest point
        """
        # Calculate distances to all points
        distances = np.sqrt((self.trajectory[:, 0] - x)**2 + 
                           (self.trajectory[:, 1] - y)**2)
        
        # Find closest point
        closest_idx = np.argmin(distances)
        
        # Ensure we're moving forward (prevent going backwards)
        if closest_idx < self.current_idx - 50:  # Allow some tolerance
            closest_idx = self.current_idx
        
        return closest_idx
    
    def find_lookahead_point(self, start_idx):
        """
        Find the target waypoint at lookahead distance from start point.
        
        Args:
            start_idx: Starting point index
            
        Returns:
            Index of target waypoint
        """
        if start_idx >= len(self.trajectory) - 1:
            return 0  # Loop back to start
        
        # Calculate cumulative distance from start point
        distances = []
        cumulative_dist = 0.0
        
        for i in range(start_idx, len(self.trajectory)):
            if i > start_idx:
                dx = self.trajectory[i, 0] - self.trajectory[i-1, 0]
                dy = self.trajectory[i, 1] - self.trajectory[i-1, 1]
                cumulative_dist += np.sqrt(dx**2 + dy**2)
            distances.append(cumulative_dist)
            
            if cumulative_dist >= self.lookahead_distance:
                return i
        
        # If lookahead distance exceeds remaining trajectory, wrap around
        # Continue from start
        remaining_dist = self.lookahead_distance - cumulative_dist
        for i in range(len(self.trajectory)):
            if i > 0:
                dx = self.trajectory[i, 0] - self.trajectory[i-1, 0]
                dy = self.trajectory[i, 1] - self.trajectory[i-1, 1]
                remaining_dist -= np.sqrt(dx**2 + dy**2)
                if remaining_dist <= 0:
                    return i
        
        return start_idx  # Fallback
    
    def publish_waypoint(self, idx):
        """
        Publish target waypoint as ROS message.
        
        Args:
            idx: Index of target waypoint in trajectory
        """
        if self.trajectory is None or idx >= len(self.trajectory):
            return
        
        # Get waypoint data
        x = self.trajectory[idx, 0]
        y = self.trajectory[idx, 1]
        psi = self.trajectory[idx, 2]
        vx = self.trajectory[idx, 3]
        
        # Create PoseStamped message
        waypoint_msg = PoseStamped()
        waypoint_msg.header = Header()
        waypoint_msg.header.stamp = rospy.Time.now()
        waypoint_msg.header.frame_id = "map"
        
        waypoint_msg.pose.position.x = x
        waypoint_msg.pose.position.y = y
        waypoint_msg.pose.position.z = 0.0
        
        # Convert yaw to quaternion
        from tf.transformations import quaternion_from_euler
        quat = quaternion_from_euler(0, 0, psi)
        waypoint_msg.pose.orientation.x = quat[0]
        waypoint_msg.pose.orientation.y = quat[1]
        waypoint_msg.pose.orientation.z = quat[2]
        waypoint_msg.pose.orientation.w = quat[3]
        
        # Publish waypoint
        self.waypoint_pub.publish(waypoint_msg)
        
        # Publish lookahead distance (can be used by controller)
        self.lookahead_pub.publish(Float64(self.lookahead_distance))


def main():
    """Main function to run the path planner node."""
    rospy.init_node('path_planner_node', anonymous=True)
    
    try:
        planner = PathPlannerNode()
        rospy.loginfo("Path Planner Node started")
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


if __name__ == '__main__':
    main()
