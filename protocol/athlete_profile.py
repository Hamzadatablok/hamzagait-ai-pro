"""
Athlete Profile Protocol
========================
Author: Hamza El Ouahdani
Version: 1.0.0
"""

from dataclasses import dataclass, field
from typing import Optional
from enum import Enum

class ShoeType(Enum):
    """Enum for different types of athletic footwear."""
    RUNNING_NEUTRAL = "Running - Neutral"
    RUNNING_STABILITY = "Running - Stability"
    RUNNING_CUSHIONED = "Running - Cushioned"
    BASKETBALL = "Basketball"
    CROSSFIT = "CrossFit/Training"
    BAREFOOT = "Barefoot/Minimalist"

@dataclass
class HRVData:
    """Data class specifically for Heart Rate Variability metrics."""
    resting_hr_bpm: int
    hrv_rmssd: float
    hrv_sdnn: float
    recovery_score: int

@dataclass
class ShoeSpecification:
    """
    Data class for shoe specifications.
    Contains all physical properties of athletic footwear.
    """
    brand: str
    model: str
    shoe_type: ShoeType
    heel_drop_mm: float
    cushioning_level: int
    arch_support: str
    weight_grams: float  # This field was missing!
    stack_height_mm: float = 30.0  # Optional field with default
    release_year: int = 2023  # Optional field with default

@dataclass
class AthleteProtocol:
    """
    Master profile for an athlete.
    This object holds all inputs from the user interface.
    """
    
    # Basic Biometrics
    name: str
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    
    # Cardiovascular & Activity
    resting_heart_rate_bpm: int
    activity_level: str
    primary_sport: str
    
    # Optional Fields
    hrv_data: Optional[HRVData] = None
    current_shoes: Optional[ShoeSpecification] = None
    
    # Auto-calculated fields
    bmi: float = field(init=False)
    max_heart_rate_bpm: int = field(init=False)
    
    def __post_init__(self):
        """
        Automatically executed after the object is created.
        Used to calculate derived fields like BMI and Max HR.
        """
        # Calculate BMI: Weight / Height(m)^2
        self.bmi = round(self.weight_kg / ((self.height_cm / 100) ** 2), 2)
        
        # Calculate Max Heart Rate: 220 - Age
        self.max_heart_rate_bpm = 220 - self.age

    def get_fitness_level(self) -> str:
        """Determines fitness level based on HRV and Resting Heart Rate."""
        if self.hrv_data:
            if self.hrv_data.recovery_score >= 80 and self.resting_heart_rate_bpm < 60:
                return "Elite Athlete 🏆"
            elif self.hrv_data.recovery_score >= 60:
                return "Advanced ✅"
        return "Intermediate 👍"