#!/usr/bin/env python3
"""
Pure Pursuit Controller Node for F1TENTH Racing

This node implements a Pure Pursuit controller that follows waypoints
published by the path planner node.

Author: Generated for Raceline Optimization Repository
"""

import rospy
import numpy as np
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import Float64
from tf.transformations import euler_from_quaternion


class PurePursuitController:
    """Pure Pursuit Controller for following waypoints."""
    
    def __init__(self):
        """Initialize the Pure Pursuit controller."""
        
        # ROS parameters
        self.wheelbase = rospy.get_param('~wheelbase', 0.324)  # meters (F1TENTH)
        self.min_lookahead = rospy.get_param('~min_lookahead', 0.5)  # meters
        self.max_lookahead = rospy.get_param('~max_lookahead', 5.0)  # meters
        self.lookahead_k = rospy.get_param('~lookahead_k', 2.0)  # speed gain
        self.max_steering_angle = rospy.get_param('~max_steering_angle', 0.4189)  # rad (24 deg)
        self.max_speed = rospy.get_param('~max_speed', 15.0)  # m/s
        
        # Current state
        self.current_pose = None
        self.current_velocity = 0.0
        self.target_waypoint = None
        
        rospy.loginfo(f"Pure Pursuit Controller: Wheelbase = {self.wheelbase} m")
        rospy.loginfo(f"Pure Pursuit Controller: Lookahead range = [{self.min_lookahead}, {self.max_lookahead}] m")
        
        # ROS subscribers
        self.pose_sub = rospy.Subscriber('/localization/pose', 
                                        PoseStamped, 
                                        self.pose_callback,
                                        queue_size=1)
        self.waypoint_sub = rospy.Subscriber('/path_planner/waypoint', 
                                            PoseStamped, 
                                            self.waypoint_callback,
                                            queue_size=1)
        self.velocity_sub = rospy.Subscriber('/vehicle/velocity', 
                                            Float64, 
                                            self.velocity_callback,
                                            queue_size=1)
        
        # ROS publishers
        self.steering_pub = rospy.Publisher('/controller/steering', 
                                           Float64, 
                                           queue_size=1)
        self.throttle_pub = rospy.Publisher('/controller/throttle', 
                                           Float64, 
                                           queue_size=1)
        self.speed_cmd_pub = rospy.Publisher('/controller/speed_command', 
                                            Float64, 
                                            queue_size=1)
        
        # Timer for control loop
        self.control_timer = rospy.Timer(rospy.Duration(0.05), self.control_loop)  # 20 Hz
    
    def pose_callback(self, msg):
        """Callback for vehicle pose updates."""
        self.current_pose = msg
    
    def waypoint_callback(self, msg):
        """Callback for target waypoint updates."""
        self.target_waypoint = msg
    
    def velocity_callback(self, msg):
        """Callback for vehicle velocity updates."""
        self.current_velocity = msg.data
    
    def control_loop(self, event):
        """Main control loop - calculates and publishes control commands."""
        if self.current_pose is None or self.target_waypoint is None:
            return
        
        # Get current position and orientation
        current_x = self.current_pose.pose.position.x
        current_y = self.current_pose.pose.position.y
        
        quaternion = (
            self.current_pose.pose.orientation.x,
            self.current_pose.pose.orientation.y,
            self.current_pose.pose.orientation.z,
            self.current_pose.pose.orientation.w
        )
        _, _, current_yaw = euler_from_quaternion(quaternion)
        
        # Get target position
        target_x = self.target_waypoint.pose.position.x
        target_y = self.target_waypoint.pose.position.y
        
        # Calculate lookahead distance (adaptive based on speed)
        lookahead_dist = self.calculate_lookahead_distance()
        
        # Calculate Pure Pursuit steering angle
        steering_angle = self.calculate_steering_angle(
            current_x, current_y, current_yaw,
            target_x, target_y, lookahead_dist
        )
        
        # Calculate target speed (from waypoint or based on curvature)
        target_speed = self.calculate_target_speed(steering_angle)
        
        # Calculate throttle command (simple speed controller)
        throttle = self.calculate_throttle(target_speed)
        
        # Publish commands
        self.steering_pub.publish(Float64(steering_angle))
        self.throttle_pub.publish(Float64(throttle))
        self.speed_cmd_pub.publish(Float64(target_speed))
    
    def calculate_lookahead_distance(self):
        """
        Calculate adaptive lookahead distance based on current speed.
        
        Returns:
            Lookahead distance in meters
        """
        lookahead = self.min_lookahead + self.lookahead_k * abs(self.current_velocity)
        lookahead = np.clip(lookahead, self.min_lookahead, self.max_lookahead)
        return lookahead
    
    def calculate_steering_angle(self, x, y, yaw, target_x, target_y, lookahead):
        """
        Calculate Pure Pursuit steering angle.
        
        Args:
            x, y: Current position
            yaw: Current heading (radians)
            target_x, target_y: Target position
            lookahead: Lookahead distance
            
        Returns:
            Steering angle in radians
        """
        # Vector from current position to target
        dx = target_x - x
        dy = target_y - y
        
        # Distance to target
        dist_to_target = np.sqrt(dx**2 + dy**2)
        
        # If target is very close, use direct angle
        if dist_to_target < 0.1:
            return 0.0
        
        # Calculate angle to target
        angle_to_target = np.arctan2(dy, dx)
        
        # Calculate relative angle (alpha in Pure Pursuit)
        alpha = angle_to_target - yaw
        
        # Normalize alpha to [-pi, pi]
        alpha = np.arctan2(np.sin(alpha), np.cos(alpha))
        
        # Pure Pursuit formula: delta = atan(2 * L * sin(alpha) / ld)
        # where L = wheelbase, ld = lookahead distance
        if abs(lookahead) < 1e-6:
            steering_angle = 0.0
        else:
            steering_angle = np.arctan2(2.0 * self.wheelbase * np.sin(alpha), 
                                       lookahead)
        
        # Limit steering angle
        steering_angle = np.clip(steering_angle, 
                                -self.max_steering_angle, 
                                self.max_steering_angle)
        
        return steering_angle
    
    def calculate_target_speed(self, steering_angle):
        """
        Calculate target speed based on steering angle (curvature).
        
        Args:
            steering_angle: Current steering angle (radians)
            
        Returns:
            Target speed in m/s
        """
        # Reduce speed in turns (simple curvature-based speed control)
        curvature_factor = 1.0 - abs(steering_angle) / self.max_steering_angle
        
        # Minimum speed to maintain control
        min_speed = 1.0  # m/s
        
        # Target speed proportional to curvature
        target_speed = min_speed + (self.max_speed - min_speed) * curvature_factor
        
        return target_speed
    
    def calculate_throttle(self, target_speed):
        """
        Calculate throttle command using simple proportional controller.
        
        Args:
            target_speed: Target speed in m/s
            
        Returns:
            Throttle command (normalized 0.0 to 1.0)
        """
        # Simple P-controller for speed
        speed_error = target_speed - self.current_velocity
        
        # Proportional gain
        kp = 0.5
        
        # Calculate throttle
        throttle = kp * speed_error
        
        # Limit throttle to [0, 1]
        throttle = np.clip(throttle, 0.0, 1.0)
        
        # If speed error is negative (too fast), return 0 (no throttle, use brake)
        if speed_error < 0:
            return 0.0
        
        return throttle


def main():
    """Main function to run the Pure Pursuit controller node."""
    rospy.init_node('pure_pursuit_controller_node', anonymous=True)
    
    try:
        controller = PurePursuitController()
        rospy.loginfo("Pure Pursuit Controller Node started")
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


if __name__ == '__main__':
    main()
