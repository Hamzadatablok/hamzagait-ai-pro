"""
HamzaGait AI Pro - Frontend Application
=======================================
Author: Hamza El Ouahdani
Version: 1.0.0
"""

# IMPORTANT: Add parent directory to Python path
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

# Now import libraries
import streamlit as st
import numpy as np
import datetime

# Import custom modules
from physics.surface_physics import SurfacePhysicsEngine, SurfaceType
from physics.impact_calculator import ImpactCalculator
from physics.energy_calculator import EnergyCalculator
from protocol.athlete_profile import AthleteProtocol
from protocol.hrv_analyzer import HRVAnalyzer
from protocol.shoe_database import ShoeDatabase
from reports.pdf_generator import PDFReportGenerator

# Configuration
st.set_page_config(
    page_title="HamzaGait AI Pro",
    page_icon="🦵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Create uploads directory
os.makedirs("uploads", exist_ok=True)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🦵 HamzaGait AI Pro")
    st.markdown("---")
    
    st.header("👤 Athlete Protocol")
    name = st.text_input("Full Name", "Hamza")
    age = st.number_input("Age (years)", 10, 80, 25)
    weight = st.number_input("Weight (kg)", 40.0, 150.0, 70.0)
    height = st.number_input("Height (cm)", 140.0, 220.0, 175.0)
    
    st.header("❤️ Cardiovascular")
    resting_hr = st.number_input("Resting Heart Rate (BPM)", 40, 100, 65)
    
    st.header("👟 Footwear")
    shoe_brand = st.text_input("Shoe Brand", "Nike")
    heel_drop = st.number_input("Heel Drop (mm)", 0, 15, 10)
    
    st.header("⚛️ Physics Settings")
    surface_name = st.selectbox(
        "Surface Type",
        options=[s.value.replace('_', ' ').title() for s in SurfaceType]
    )
    
    jump_height = st.number_input("Jump Height (cm)", 0.0, 100.0, 0.0)
    velocity = st.slider("Velocity (m/s)", 0.5, 10.0, 2.0)
    distance = st.number_input("Distance (m)", 0.0, 5000.0, 100.0)
    
    st.header("🎥 Video Analysis")
    uploaded_video = st.file_uploader(
        "Upload Walking/Running Video",
        type=['mp4', 'avi', 'mov'],
        help="Record from side view for best results"
    )
    
    if uploaded_video is not None:
        video_path = os.path.join("uploads", uploaded_video.name)
        with open(video_path, "wb") as f:
            f.write(uploaded_video.getbuffer())
        st.success("✅ Video uploaded!")
        st.video(uploaded_video)

# Main Content
st.markdown('<h1 class="main-header">🦵 HamzaGait AI Pro</h1>', unsafe_allow_html=True)
st.markdown("### Advanced Biomechanical Analysis System with Physics Engine")
st.markdown("---")

# Tabs
tab1, tab2, tab3 = st.tabs(["⚛️ Physics Analysis", "🫀 HRV & Recovery", "📊 Report"])

# Tab 1: Physics Analysis
with tab1:
    st.header("⚛️ Advanced Physics Calculations")
    st.markdown("Calculate ground reaction forces, impact analysis, and energy expenditure")
    
    if st.button("🚀 Calculate Forces", type="primary", use_container_width=True):
        try:
            # Map UI string to Enum
            selected_surface_str = surface_name.lower().replace(' ', '_')
            selected_surface = SurfaceType(selected_surface_str)
            
            # Initialize physics engine
            engine = SurfacePhysicsEngine(selected_surface)
            
            # 1. Calculate Ground Reaction Force
            with st.spinner("Calculating GRF..."):
                grf_res = engine.calculate_ground_reaction_force(
                    mass_kg=weight,
                    acceleration=2.0,
                    jump_height=jump_height/100  # Convert to meters
                )
            
            # 2. Calculate Impact Force
            with st.spinner("Calculating Impact..."):
                impact_res = engine.calculate_impact_force(
                    mass_kg=weight,
                    velocity=velocity,
                    contact_time=0.1
                )
            
            # 3. Calculate Energy Expenditure
            with st.spinner("Calculating Energy..."):
                energy_res = EnergyCalculator.calculate_movement_energy(
                    mass_kg=weight,
                    distance_m=distance,
                    speed_ms=velocity,
                    surface_efficiency=engine.surface.elasticity
                )
            
            # Display Results
            st.success("✅ Analysis Complete!")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="Ground Reaction Force",
                    value=f"{grf_res['grf_lbs']:.1f} LBS",
                    delta=f"{grf_res['grf_bodyweight_ratio']}x Bodyweight"
                )
            
            with col2:
                st.metric(
                    label="Impact Force",
                    value=f"{impact_res['impact_lbs']:.1f} LBS",
                    delta=f"{impact_res['g_force']:.1f} G-Force"
                )
            
            with col3:
                st.metric(
                    label="Injury Risk",
                    value=impact_res['injury_risk'].split()[0],
                    delta=impact_res['injury_risk']
                )
            
            with col4:
                st.metric(
                    label="Energy Expenditure",
                    value=f"{energy_res['energy_calories']:.1f} kcal",
                    delta=f"{energy_res['energy_joules']:.0f} J"
                )
            
            # Save to session state for PDF
            st.session_state['physics_results'] = {
                'grf_lbs': grf_res['grf_lbs'],
                'grf_ratio': grf_res['grf_bodyweight_ratio'],
                'impact_lbs': impact_res['impact_lbs'],
                'g_force': impact_res['g_force'],
                'injury_risk': impact_res['injury_risk'],
                'energy_cal': energy_res['energy_calories'],
                'energy_j': energy_res['energy_joules'],
                'surface_name': grf_res['surface_name']
            }
            
            # Detailed Information
            st.markdown("---")
            st.subheader("📊 Detailed Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.info(f"""
                **Surface:** {grf_res['surface_name']}  
                **Energy Loss:** {grf_res['energy_loss_joules']:.1f} J  
                **Absorption:** {impact_res['absorbed_by_surface_percent']}%
                """)
            
            with col2:
                st.warning(f"""
                **Velocity:** {velocity} m/s  
                **Jump Height:** {jump_height} cm  
                **Distance:** {distance} m
                """)
            
            # Recommendations
            st.markdown("---")
            st.subheader("💡 Recommendations")
            
            if impact_res['g_force'] > 5:
                st.error("⚠️ High impact detected! Consider softer surface or better cushioning")
            
            if engine.surface.damping_factor > 0.7:
                st.warning(f"🏖️ {grf_res['surface_name']} absorbs {engine.surface.damping_factor*100:.0f}% of force - higher energy cost expected")
            
            if jump_height > 30:
                st.info("🏋️ Excellent jump height! Focus on proper landing mechanics to reduce injury risk")
            
            if weight / ((height/100)**2) > 25:
                st.info("💡 Consider low-impact surfaces (trampoline, rubber track) to protect joints")
        
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Tab 2: HRV & Recovery
with tab2:
    st.header("🫀 Heart Rate Variability Analysis")
    st.markdown("Assess recovery status and training readiness")
    
    col1, col2 = st.columns(2)
    
    with col1:
        hrv_rmssd = st.number_input(
            "HRV RMSSD (ms)",
            min_value=0.0,
            max_value=200.0,
            value=35.0,
            help="Root Mean Square of Successive Differences"
        )
    
    with col2:
        hrv_sdnn = st.number_input(
            "HRV SDNN (ms)",
            min_value=0.0,
            max_value=200.0,
            value=40.0,
            help="Standard Deviation of NN intervals"
        )
    
    if st.button("Analyze HRV", type="primary", use_container_width=True):
        try:
            # Simulate RR intervals (in real app, get from device)
            # Using input values to generate realistic intervals
            base_rr = 60000 / resting_hr
            simulated_rr = [
                base_rr + (hrv_rmssd * 0.5),
                base_rr - (hrv_rmssd * 0.3),
                base_rr + (hrv_rmssd * 0.7),
                base_rr - (hrv_rmssd * 0.4),
                base_rr + (hrv_rmssd * 0.6)
            ]
            
            analyzer = HRVAnalyzer(simulated_rr)
            hrv_results = analyzer.analyze()
            
            # Display Results
            st.success("✅ HRV Analysis Complete!")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    label="Stress Level",
                    value=hrv_results['stress_level'].split('(')[0],
                    delta=hrv_results['stress_level']
                )
            
            with col2:
                readiness = hrv_results['readiness_score']
                st.metric(
                    label="Readiness Score",
                    value=f"{readiness}/100",
                    delta="Ready to Train" if readiness > 70 else "Needs Recovery"
                )
            
            with col3:
                st.metric(
                    label="Heart Rate",
                    value=f"{hrv_results['heart_rate_bpm']:.0f} BPM",
                    delta="Resting"
                )
            
            # Save to session state
            st.session_state['hrv_results'] = hrv_results
            
            # Detailed Info
            st.markdown("---")
            st.subheader("📊 Detailed Metrics")
            
            st.info(f"""
            **RMSSD:** {hrv_rmssd} ms (Your input)  
            **SDNN:** {hrv_sdnn} ms (Your input)  
            **Calculated RMSSD:** {hrv_results['rmssd']} ms  
            **Calculated SDNN:** {hrv_results['sdnn']} ms
            """)
            
            # Interpretation
            st.markdown("---")
            st.subheader("💡 Interpretation")
            
            if hrv_results['readiness_score'] >= 80:
                st.success(" Excellent recovery! You're ready for intense training.")
            elif hrv_results['readiness_score'] >= 60:
                st.info("👍 Good recovery. Moderate training recommended.")
            elif hrv_results['readiness_score'] >= 40:
                st.warning("⚠️ Partial recovery. Light training or rest advised.")
            else:
                st.error("🚨 Poor recovery. Rest day strongly recommended!")
        
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Tab 3: Report
with tab3:
    st.header("📊 Comprehensive Report")
    st.markdown("Generate and download your analysis report")
    
    # Display Summary
    st.subheader("📋 Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Athlete Information:**")
        bmi = weight / ((height/100)**2)
        st.write(f"• **Name:** {name}")
        st.write(f"• **Age:** {age} years")
        st.write(f"• **Weight:** {weight} kg")
        st.write(f"• **Height:** {height} cm")
        st.write(f"• **BMI:** {bmi:.1f}")
        
        if bmi < 18.5:
            st.caption("Category: Underweight ⚠️")
        elif bmi < 25:
            st.caption("Category: Normal Weight ✅")
        elif bmi < 30:
            st.caption("Category: Overweight ⚠️")
        else:
            st.caption("Category: Obese 🚨")
    
    with col2:
        st.markdown("**Analysis Settings:**")
        st.write(f"• **Surface:** {surface_name}")
        st.write(f"• **Shoe:** {shoe_brand} ({heel_drop}mm drop)")
        st.write(f"• **Resting HR:** {resting_hr} BPM")
        st.write(f"• **Velocity:** {velocity} m/s")
        st.write(f"• **Distance:** {distance} m")
    
    st.markdown("---")
    
    # Download Buttons
    st.subheader("📥 Download Reports")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # PDF Download
        if 'physics_results' in st.session_state:
            if st.button("📄 Generate PDF", type="primary", use_container_width=True):
                try:
                    athlete_data = {
                        'name': name,
                        'age': age,
                        'weight': weight,
                        'height': height,
                        'bmi': round(bmi, 1),
                        'resting_hr': resting_hr,
                        'surface': surface_name,
                        'shoe_brand': shoe_brand
                    }
                    
                    generator = PDFReportGenerator()
                    pdf_bytes = generator.generate_analysis_report(
                        athlete_data,
                        st.session_state['physics_results'],
                        st.session_state.get('hrv_results')
                    )
                    
                    st.download_button(
                        label="⬇️ Download PDF Report",
                        data=pdf_bytes,
                        file_name=f"HamzaGait_Report_{name}_{datetime.datetime.now().strftime('%Y%m%d')}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                    
                    st.success("✅ PDF generated successfully!")
                    
                except Exception as e:
                    st.error(f"❌ Error generating PDF: {str(e)}")
        else:
            st.info("👆 Calculate forces first (Tab 1)")
    
    with col2:
        # CSV Download
        csv_data = f"""Name,Age,Weight,Height,BMI,Surface,Resting HR,Velocity,Distance
{name},{age},{weight},{height},{bmi:.1f},{surface_name},{resting_hr},{velocity},{distance}"""
        
        st.download_button(
            label="📊 Download CSV Data",
            data=csv_data,
            file_name=f"HamzaGait_Data_{name}.csv",
            mime="text/csv",
            use_container_width=True
        )
    
    with col3:
        # Shoe Recommendation
        shoe_db = ShoeDatabase()
        recommendations = shoe_db.recommend_shoe(bmi, "running")
        
        st.info(f"**Recommended Shoes:**")
        for shoe in recommendations[:2]:
            st.write(f"• {shoe.brand} {shoe.model}")
            st.write(f" - Heel Drop: {shoe.heel_drop_mm}mm")
            st.write(f"  - Cushioning: {shoe.cushioning_level}/10")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p><strong>HamzaGait AI Pro</strong> | Advanced Biomechanical Analysis System</p>
    <p>Made with ❤️ by Hamza El Ouahdani | Physics-Powered Biomechanical Analysis</p>
    <p>GitHub: github.com/Hamzadatablok/hamzagait-ai-pro</p>
</div>
""", unsafe_allow_html=True)