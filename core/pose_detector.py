"""
Pose Detector Module
====================
Author: Hamza El Ouahdani
Version: 1.0.0

Role:
Integrates with MediaPipe to detect human pose from video.
Extracts landmarks (joint coordinates) and calculates biomechanical 
angles like the knee flexion angle during gait.
"""

import mediapipe as mp
import cv2
import numpy as np
import math

class PoseDetector:
    """
    Wrapper for MediaPipe Pose detection.
    """
    
    def __init__(self):
        """Initialize MediaPipe Pose model."""
        self.mp_pose = mp.solutions.pose
        # Set detection confidence to ensure accurate tracking
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
    
    def extract_landmarks(self, video_path: str) -> list:
        """
        Process a video file and return a list of landmarks for every frame.
        
        Parameters:
        -----------
        video_path : str
            Path to the video file.
            
        Returns:
        --------
        list : List of dictionaries containing coordinates for Left Hip, Knee, and Ankle.
        """
        cap = cv2.VideoCapture(video_path)
        landmarks_frames = []
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            # MediaPipe expects RGB images
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.pose.process(rgb_frame)
            
            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                
                # Extract coordinates (normalized 0.0 to 1.0)
                # We only need lower body for gait analysis
                frame_data = {
                    'left_hip': (landmarks[23].x, landmarks[23].y),
                    'left_knee': (landmarks[25].x, landmarks[25].y),
                    'left_ankle': (landmarks[27].x, landmarks[27].y)
                }
                landmarks_frames.append(frame_data)
        
        cap.release()
        return landmarks_frames
    
    def calculate_joint_angles(self, landmarks: list) -> list:
        """
        Calculate the angle at the knee joint for each frame.
        
        Logic:
        Calculates the angle between three points: Hip -> Knee -> Ankle.
        """
        angles = []
        
        for frame_lm in landmarks:
            knee_angle = self._calculate_angle(
                frame_lm['left_hip'],
                frame_lm['left_knee'],
                frame_lm['left_ankle']
            )
            angles.append(knee_angle)
        
        return angles
    
    def _calculate_angle(self, p1, p2, p3):
        """
        Helper function to calculate the angle between three points.
        Uses the Law of Cosines.
        """
        # Calculate lengths of the sides of the triangle
        a = math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)
        b = math.sqrt((p3[0]-p2[0])**2 + (p3[1]-p2[1])**2)
        c = math.sqrt((p3[0]-p1[0])**2 + (p3[1]-p1[1])**2)
        
        # Law of Cosines: c^2 = a^2 + b^2 - 2ab cos(theta)
        # theta = acos((a^2 + b^2 - c^2) / 2ab)
        angle_rad = math.acos((a**2 + b**2 - c**2) / (2 * a * b))
        
        # Convert to degrees
        return round(math.degrees(angle_rad), 2)