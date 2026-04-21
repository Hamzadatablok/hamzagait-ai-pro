"""
Energy Expenditure Calculator
=============================
Author: Hamza El Ouahdani
Version: 1.0.0

Role:
Calculates the metabolic cost of movement. It uses a base metabolic rate 
for walking/running and modifies it based on surface properties (efficiency).
For example, sand has low efficiency, meaning the athlete must burn more 
calories to move the same distance compared to concrete.

Equation:
---------
Energy = Mass * Distance * (Base_Cost * Surface_Penalty)
"""

class EnergyCalculator:
    """
    Calculator for energy expenditure during locomotion.
    """
    
    @staticmethod
    def calculate_movement_energy(mass_kg: float,
                                  distance_m: float,
                                  speed_ms: float,
                                  surface_efficiency: float,
                                  elevation_gain_m: float = 0.0) -> dict:
        """
        Calculate total energy required to move a specific distance on a surface.
        
        Parameters:
        -----------
        mass_kg : float
            Athlete mass (kg).
        distance_m : float
            Total distance covered (meters).
        speed_ms : float
            Average speed (m/s).
        surface_efficiency : float
            Coefficient of the surface (0.0 to 1.0).
            1.0 = Perfect energy return.
            0.1 = High energy loss (e.g., soft sand).
        elevation_gain_m : float
            Vertical height climbed (meters).
            
        Returns:
        --------
        dict : Dictionary containing 'energy_joules', 'energy_calories', and 'efficiency_rating'.
        """
        
        # Base metabolic cost for walking (Joules per kg per meter)
        BASE_COST = 0.9
        
        # Speed adjustment factor: faster = less efficient per meter
        speed_factor = 1.0 + (abs(speed_ms - 1.4) * 0.1)
        
        # Calculate surface penalty: 
        # If efficiency is low (0.1), penalty is high (10x)
        surface_penalty = 1.0 / surface_efficiency if surface_efficiency > 0 else 10.0
        
        # Total energy for horizontal movement
        energy_joules = mass_kg * distance_m * BASE_COST * speed_factor * surface_penalty
        
        # Add energy for vertical climb (Potential Energy: m*g*h)
        if elevation_gain_m > 0:
            potential_energy = mass_kg * 9.81 * elevation_gain_m
            energy_joules += potential_energy
        
        # Convert Joules to Calories (1 Cal = 4184 Joules)
        energy_calories = energy_joules / 4184.0
        
        return {
            'energy_joules': round(energy_joules, 2),
            'energy_calories': round(energy_calories, 2),
            'efficiency_rating': EnergyCalculator._rate_efficiency(surface_penalty)
        }
    
    @staticmethod
    def _rate_efficiency(penalty: float) -> str:
        """Internal method to give a qualitative rating of energy efficiency."""
        if penalty < 1.2:
            return "Excellent (High Efficiency)"
        elif penalty < 1.5:
            return "Good"
        elif penalty < 2.5:
            return "Moderate"
        else:
            return "Poor (High Energy Cost)"