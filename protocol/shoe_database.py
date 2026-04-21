"""
Sports Shoe Database
====================
Author: Hamza El Ouahdani
Version: 1.0.0

Role:
Stores a dictionary of popular sports shoes and their physical properties.
Provides a recommendation engine to suggest suitable shoes for the athlete.
"""

from protocol.athlete_profile import ShoeSpecification, ShoeType

class ShoeDatabase:
    """
    Database containing specifications for various athletic shoes.
    """
    
    SHOES = {
        "nike_pegasus": ShoeSpecification(
            brand="Nike", model="Air Zoom Pegasus 40",
            shoe_type=ShoeType.RUNNING_NEUTRAL,
            heel_drop_mm=10.0, cushioning_level=7,
            arch_support="Medium", weight_grams=280
        ),
        "adidas_ultraboost": ShoeSpecification(
            brand="Adidas", model="Ultraboost 23",
            shoe_type=ShoeType.RUNNING_CUSHIONED,
            heel_drop_mm=10.0, cushioning_level=9,
            arch_support="High", weight_grams=310
        ),
        "nike_metcon": ShoeSpecification(
            brand="Nike", model="Metcon 9",
            shoe_type=ShoeType.CROSSFIT,
            heel_drop_mm=4.0, cushioning_level=5,
            arch_support="Medium", weight_grams=320
        ),
        "asics_kayano": ShoeSpecification(
            brand="ASICS", model="GEL-Kayano 30",
            shoe_type=ShoeType.RUNNING_STABILITY,
            heel_drop_mm=10.0, cushioning_level=8,
            arch_support="High", weight_grams=315
        )
    }
    
    @classmethod
    def recommend_shoe(cls, bmi: float, sport: str) -> list:
        """
        Recommend shoes based on athlete's BMI and primary sport.
        
        Logic:
        - High BMI (>30) requires maximum cushioning to protect joints.
        - CrossFit requires stability (low heel drop, firm sole).
        - Running requires neutral or stability shoes.
        """
        recommendations = []
        
        # Check BMI for cushioning needs
        if bmi > 30:
            recommendations.append(cls.SHOES["adidas_ultraboost"])
            recommendations.append(cls.SHOES["asics_kayano"])
        
        # Check Sport type
        if "running" in sport.lower():
            if bmi <= 30:
                recommendations.append(cls.SHOES["nike_pegasus"])
        
        if "crossfit" in sport.lower():
            recommendations.append(cls.SHOES["nike_metcon"])
            
        if not recommendations:
            # Default recommendation
            recommendations.append(cls.SHOES["nike_pegasus"])
            
        return recommendations