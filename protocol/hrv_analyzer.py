"""
Heart Rate Variability (HRV) Analyzer
=====================================
Author: Hamza El Ouahdani
Version: 1.0.0

Role:
Analyzes physiological stress and recovery status.
It uses metrics like RMSSD (Root Mean Square of Successive Differences) 
to determine the balance of the autonomic nervous system (Stress vs. Recovery).
"""

import numpy as np
from typing import List

class HRVAnalyzer:
    """
    Analyzer for HRV metrics to assess athlete readiness.
    """
    
    def __init__(self, rr_intervals_ms: List[float]):
        """
        Initialize with RR intervals (time between beats in milliseconds).
        
        Parameters:
        -----------
        rr_intervals_ms : list of float
            A list of time intervals between heartbeats in ms.
            Example: [800, 820, 790, 810, ...]
        """
        self.rr_intervals = np.array(rr_intervals_ms)
        # Calculate average Heart Rate (BPM) from RR intervals
        # BPM = 60,000 ms / Average RR interval
        self.hr = 60000.0 / np.mean(self.rr_intervals)
    
    def calculate_rmssd(self) -> float:
        """
        Calculate RMSSD (Root Mean Square of Successive Differences).
        This is the primary marker for parasympathetic (rest and digest) activity.
        """
        # Differences between consecutive beats
        diff = np.diff(self.rr_intervals)
        # Square them, take mean, then square root
        rmssd = np.sqrt(np.mean(diff ** 2))
        return round(rmssd, 2)
    
    def calculate_sdnn(self) -> float:
        """
        Calculate SDNN (Standard Deviation of NN intervals).
        Measures overall variability and general health.
        """
        return round(np.std(self.rr_intervals), 2)
    
    def calculate_readiness_score(self, rmssd: float, sdnn: float) -> int:
        """
        Calculate an overall 'Readiness Score' from 0 to 100.
        Higher score = Better prepared for training.
        
        Logic:
        - 50% weight on RMSSD (Recovery)
        - 30% weight on SDNN (General Variability)
        - 20% weight on Resting Heart Rate (Lower is better)
        """
        # Normalize RMSSD (assuming 50ms is a high baseline)
        rmssd_score = min(rmssd / 50.0, 1.0) * 50
        
        # Normalize SDNN (assuming 50ms is a high baseline)
        sdnn_score = min(sdnn / 50.0, 1.0) * 30
        
        # Normalize HR (lower is better, assuming 60 is good, 100 is bad)
        hr_score = max(0.0, (100.0 - self.hr) / 40.0) * 20
        
        return int(rmssd_score + sdnn_score + hr_score)
    
    def analyze(self) -> dict:
        """
        Run full analysis and return results.
        """
        rmssd = self.calculate_rmssd()
        sdnn = self.calculate_sdnn()
        
        return {
            'rmssd': rmssd,
            'sdnn': sdnn,
            'heart_rate_bpm': round(self.hr, 1),
            'readiness_score': self.calculate_readiness_score(rmssd, sdnn),
            'stress_level': self._assess_stress(rmssd)
        }

    def _assess_stress(self, rmssd: float) -> str:
        """Simple stress assessment based on RMSSD."""
        if rmssd > 50:
            return "Low Stress (Ready to Train)"
        elif rmssd > 30:
            return "Moderate Stress"
        else:
            return "High Stress (Needs Recovery)"