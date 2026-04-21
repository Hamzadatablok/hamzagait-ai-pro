"""
PDF Report Generator
====================
Author: Hamza El Ouahdani
Version: 1.0.0

Role:
Generates a downloadable PDF report containing all analysis results.
It formats the data into professional tables and includes sections for:
- Athlete Profile
- Physics Analysis (GRF, Impact)
- HRV Recovery Status
"""

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from datetime import datetime
import io

class PDFReportGenerator:
    """
    Generator for PDF reports.
    """
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.styles.add(ParagraphStyle(name='Center', alignment=TA_CENTER))
    
    def generate_analysis_report(self, athlete_data: dict, 
                                 physics_results: dict,
                                 hrv_results: dict = None) -> bytes:
        """
        Create the PDF document and return it as bytes.
        
        Parameters:
        -----------
        athlete_data : dict
            Personal information (Name, Age, Weight, etc.)
        physics_results : dict
            Calculated physics data (GRF, Impact, Risk)
        hrv_results : dict, optional
            Heart Rate Variability data
            
        Returns:
        --------
        bytes : The PDF file content.
        """
        
        buffer = io.BytesIO()
        
        # Setup document with landscape A4 paper size
        doc = SimpleDocTemplate(buffer, pagesize=landscape(A4),
                                rightMargin=2*cm, leftMargin=2*cm,
                                topMargin=2*cm, bottomMargin=2*cm)
        
        elements = []
        
        # --- Title Section ---
        title = Paragraph("HamzaGait AI Pro - Analysis Report", self.styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 0.5*cm))
        elements.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}", 
                                  self.styles['Normal']))
        elements.append(Spacer(1, 0.5*cm))
        
        # --- Athlete Profile Table ---
        elements.append(Paragraph("Athlete Profile", self.styles['Heading2']))
        
        profile_data = [
            ['Parameter', 'Value'],
            ['Name', athlete_data.get('name', 'N/A')],
            ['Age', f"{athlete_data.get('age', 'N/A')} years"],
            ['Weight', f"{athlete_data.get('weight', 'N/A')} kg"],
            ['Height', f"{athlete_data.get('height', 'N/A')} cm"],
            ['BMI', f"{athlete_data.get('bmi', 'N/A')}"]
        ]
        
        table1 = Table(profile_data, colWidths=[4*cm, 4*cm])
        table1.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(table1)
        elements.append(Spacer(1, 1*cm))
        
        # --- Physics Analysis Table ---
        elements.append(Paragraph("Physics Analysis", self.styles['Heading2']))
        
        if physics_results:
            physics_data = [
                ['Metric', 'Value', 'Unit'],
                ['Ground Reaction Force', f"{physics_results.get('grf_lbs', 0):.1f}", 'LBS'],
                ['Impact Force', f"{physics_results.get('impact_lbs', 0):.1f}", 'LBS'],
                ['G-Force', f"{physics_results.get('g_force', 0):.1f}", 'G'],
                ['Injury Risk', physics_results.get('injury_risk', 'N/A'), ''],
                ['Energy Expenditure', f"{physics_results.get('energy_cal', 0):.1f}", 'kcal']
            ]
            
            table2 = Table(physics_data, colWidths=[4*cm, 3*cm, 2*cm])
            table2.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.darkgreen),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table2)
        
        # --- Footer ---
        elements.append(Spacer(1, 2*cm))
        footer = Paragraph(
            "HamzaGait AI Pro | Professional Biomechanical Analysis",
            ParagraphStyle('Footer', fontSize=8, alignment=TA_CENTER)
        )
        elements.append(footer)
        
        # Build PDF
        doc.build(elements)
        buffer.seek(0)
        return buffer.getvalue()