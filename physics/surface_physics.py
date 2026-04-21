"""
Surface Physics Engine
Calculates forces on different surfaces: Sand, Concrete, Trampoline, etc.
"""

import numpy as np
from enum import Enum
from dataclasses import dataclass

class SurfaceType(Enum):
    CONCRETE = "concrete"
    SAND_SOFT = "sand_soft"
    SAND_HARD = "sand_hard"
    GRASS = "grass"
    TRAMPOLINE = "trampoline"
    SPRING_FLOOR = "spring_floor"
    TREADMILL = "treadmill"
    TRACK_RUBBER = "track_rubber"

@dataclass
class SurfaceProperties:
    """Physical properties of each surface"""
    name: str
    elasticity: float  # 0-1 (energy return)
    friction_coefficient: float
    hardness: float  # 0-10
    energy_return: float  # Percentage
    damping_factor: float  # Energy absorption

class SurfacePhysicsEngine:
    """Calculate forces based on surface type"""
    
    SURFACE_DATABASE = {
        SurfaceType.CONCRETE: SurfaceProperties(
            name="Concrete", elasticity=0.1, friction_coefficient=0.7,
            hardness=9.0, energy_return=0.10, damping_factor=0.9
        ),
        SurfaceType.SAND_SOFT: SurfaceProperties(
            name="Soft Sand", elasticity=0.05, friction_coefficient=1.2,
            hardness=1.0, energy_return=0.05, damping_factor=0.6
        ),
        SurfaceType.SAND_HARD: SurfaceProperties(
            name="Hard Sand", elasticity=0.15, friction_coefficient=0.9,
            hardness=3.0, energy_return=0.15, damping_factor=0.75
        ),
        SurfaceType.TRAMPOLINE: SurfaceProperties(
            name="Trampoline", elasticity=0.85, friction_coefficient=0.3,
            hardness=0.5, energy_return=0.75, damping_factor=0.2
        ),
        SurfaceType.SPRING_FLOOR: SurfaceProperties(
            name="Spring Floor", elasticity=0.65, friction_coefficient=0.5,
            hardness=2.0, energy_return=0.60, damping_factor=0.3
        ),
        SurfaceType.GRASS: SurfaceProperties(
            name="Grass", elasticity=0.25, friction_coefficient=0.6,
            hardness=2.5, energy_return=0.20, damping_factor=0.6
        ),
        SurfaceType.TREADMILL: SurfaceProperties(
            name="Treadmill", elasticity=0.40, friction_coefficient=0.5,
            hardness=4.0, energy_return=0.35, damping_factor=0.5
        ),
        SurfaceType.TRACK_RUBBER: SurfaceProperties(
            name="Rubber Track", elasticity=0.50, friction_coefficient=0.8,
            hardness=5.0, energy_return=0.45, damping_factor=0.4
        )
    }
    
    def __init__(self, surface_type: SurfaceType):
        self.surface = self.SURFACE_DATABASE[surface_type]
    
    def calculate_ground_reaction_force(self, mass_kg: float, 
                                       acceleration: float,
                                       jump_height: float = 0) -> dict:
        """Calculate Ground Reaction Force (GRF)"""
        G = 9.81
        
        basic_grf = mass_kg * (G + acceleration)
        energy_loss = basic_grf * self.surface.damping_factor
        adjusted_grf = basic_grf - energy_loss
        
        if jump_height > 0:
            takeoff_velocity = np.sqrt(2 * G * jump_height)
            jump_force = (mass_kg * takeoff_velocity) / 0.2
            adjusted_grf += jump_force
        
        grf_lbs = adjusted_grf * 0.224809
        
        return {
            'grf_newton': round(adjusted_grf, 2),
            'grf_lbs': round(grf_lbs, 2),
            'grf_bodyweight_ratio': round(adjusted_grf / (mass_kg * G), 2),
            'energy_loss_joules': round(energy_loss, 2),
            'surface_name': self.surface.name
        }
    
    def calculate_impact_force(self, mass_kg: float, 
                               velocity: float,
                               contact_time: float = 0.1) -> dict:
        """Calculate Impact Force on landing"""
        momentum = mass_kg * velocity
        impact_force = momentum / contact_time
        
        absorbed_force = impact_force * self.surface.damping_factor
        net_impact = impact_force - absorbed_force
        
        impact_lbs = net_impact * 0.224809
        g_force = net_impact / (mass_kg * 9.81)
        
        return {
            'impact_newton': round(net_impact, 2),
            'impact_lbs': round(impact_lbs, 2),
            'g_force': round(g_force, 2),
            'absorbed_by_surface_percent': round(self.surface.damping_factor * 100, 1),
            'injury_risk': self._assess_injury_risk(g_force)
        }
    
    def _assess_injury_risk(self, g_force: float) -> str:
        if g_force < 3:
            return "Low Risk ✅"
        elif g_force < 5:
            return "Moderate Risk ⚠️"
        elif g_force < 8:
            return "High Risk 🚨"
        else:
            return "Very High Risk ⛔"