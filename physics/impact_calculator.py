"""
Impact Force Calculator
=======================
Author: Hamza El Ouahdani
Version: 1.0.0

Role:
This module calculates the vertical impact force exerted on the athlete's 
joints upon landing. It converts momentum into force over a specific 
time duration (contact time) and assesses injury risk based on G-Force thresholds.

Equations:
----------
1. Momentum: p = m * v
2. Impact Force: F = (p / t)
3. G-Force: G = F / (m * 9.81)
"""

import numpy as np

class ImpactCalculator:
    """
    Calculator for landing impact forces and injury assessment.
    """
    
    @staticmethod
    def calculate_landing_force(mass_kg: float, 
                                drop_height_m: float,
                                contact_time_s: float = 0.1) -> dict:
        """
        Calculate the force generated when an athlete lands from a height.
        
        Physics Logic:
        1. Calculate velocity upon impact using conservation of energy: v = sqrt(2gh)
        2. Calculate momentum: p = m * v
        3. Calculate force using impulse-momentum theorem: F = p / t
        
        Parameters:
        -----------
        mass_kg : float
            Body mass in kilograms.
        drop_height_m : float
            Height of the jump/drop in meters.
        contact_time_s : float
            Time in seconds the foot is in contact with the ground during impact.
            Average for humans is ~0.08s to 0.15s.
            
        Returns:
        --------
        dict : A dictionary containing:
            - 'velocity_ms': Impact velocity (m/s)
            - 'force_newton': Total impact force (N)
            - 'force_lbs': Total impact force (LBS)
            - 'g_force': Multiples of body weight (G)
            - 'injury_risk': Qualitative risk assessment
        """
        
        # Constant for gravity
        GRAVITY = 9.81
        
        # 1. Calculate Impact Velocity
        # v^2 = 2 * g * h
        velocity = np.sqrt(2 * GRAVITY * drop_height_m)
        
        # 2. Calculate Impact Force
        # F = (m * v) / t
        # We divide by time to get the rate of change of momentum (Force)
        force_newton = (mass_kg * velocity) / contact_time_s
        force_lbs = force_newton * 0.224809
        
        # 3. Calculate G-Force
        # How many times the body weight is this force?
        body_weight_newton = mass_kg * GRAVITY
        g_force = force_newton / body_weight_newton
        
        # 4. Assess Risk
        injury_risk = ImpactCalculator._assess_injury_risk(g_force)
        
        return {
            'velocity_ms': round(velocity, 2),
            'force_newton': round(force_newton, 2),
            'force_lbs': round(force_lbs, 2),
            'g_force': round(g_force, 2),
            'injury_risk': injury_risk
        }
    
    @staticmethod
    def _assess_injury_risk(g_force: float) -> dict:
        """
        Internal method to determine injury risk level based on G-Force thresholds.
        
        Thresholds (Scientific Standards):
        - < 3G: Safe (Walking/Soft landing)
        - 3G - 5G: Caution (Running/Standard Jump)
        - 5G - 8G: Danger (High impact)
        - > 8G: Critical (Risk of fracture/ligament tear)
        """
        
        if g_force < 3.0:
            return {'level': 'Safe', 'color': 'green', 'emoji': '✅'}
        elif g_force < 5.0:
            return {'level': 'Caution', 'color': 'yellow', 'emoji': '⚠️'}
        elif g_force < 8.0:
            return {'level': 'Danger', 'color': 'orange', 'emoji': '🚨'}
        else:
            return {'level': 'Critical', 'color': 'red', 'emoji': '⛔'}