import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page Configuration
st.set_page_config(
    page_title="Bundu Block Crèche Profiling Report",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f4788;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: bold;
        margin: 0.5rem 0;
    }
    .metric-label {
        font-size: 1rem;
        opacity: 0.9;
    }
    .insight-box {
        background-color: #f0f8ff;
        border-left: 5px solid #1f4788;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .challenge-box {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .recommendation-box {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 3rem;
        padding: 0 2rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.image("ekjut_logo.jpg", use_container_width=True)

st.sidebar.image("https://via.placeholder.com/300x100/1f4788/ffffff?text=EKJUT+NGO", use_container_width=True)
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Executive Summary", "Geographic Mapping", "Enrollment Analysis", 
     "Infrastructure Profile", "Resource Inventory", "Performance Dashboard",
     "Challenges & Recommendations", "Detailed Crèche Profiles"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Report Details")
st.sidebar.info("""
**Author:** Surya Pratap Singh Gaur  
**Institution:** TISS Mumbai  
**Program:** MPH (Health Administration)  
**Organization:** EKJUT  
**Location:** Bundu Block, Ranchi, Jharkhand  
**Total Crèches:** 18  
**Total Enrollment:** 225 children
""")

# Data Preparation
creche_data = pd.DataFrame({
    'Crèche': ['Aamjoda', 'Madhukama', 'Tilaimarcha', 'Humta', 'Omanburu', 
               'Baruhatu', 'Ghaberiya', 'Chaduwada', 'Bodkolma', 'Gutuhatu',
               'Gidibatoli', 'Baredih', 'Banaburu', 'Reda', 'Arradih', 
               'Labga', 'Lohahatu', 'Gitildih'],
    'Enrollment_Rate': [100.0, 76.2, 76.5, 73.7, 73.3, 70.0, 65.2, 63.2, 60.0, 50.0,
                        48.0, 46.7, 45.0, 44.0, 40.0, 39.3, 25.0, 23.1],
    'Enrolled': [15, 16, 13, 14, 11, 14, 15, 12, 12, 10, 12, 14, 9, 11, 8, 11, 6, 9],
    'Eligible': [15, 21, 17, 19, 15, 20, 23, 19, 20, 20, 25, 30, 20, 25, 20, 28, 24, 39],
    'Gram_Panchayat': ['Tunju', 'Humta', 'Edilhatu', 'Humta', 'Humta', 'Baruhatu', 
                       'Other', 'Other', 'Edilhatu', 'Other', 'Baruhatu', 'Tunju',
                       'Edilhatu', 'Other', 'Edilhatu', 'Other', 'Other', 'Humta'],
    'Distance_Category': ['High', 'High', 'High', 'High', 'Moderate', 'High', 
                          'Moderate', 'Moderate', 'Moderate', 'Low', 'Moderate', 
                          'Moderate', 'Low', 'Moderate', 'Low', 'Low', 'Low', 'Low']
})

infrastructure_data = pd.DataFrame({
    'Component': ['Electricity', 'Lighting', 'Ventilation', 'Windows', 'Natural Light',
                  'Fencing', 'Separate Kitchen', 'Sleeping Corner', 'Water Supply',
                  'Water Purification', 'Toilet Facility'],
    'Available': [17, 10, 11, 18, 17, 18, 15, 15, 6, 7, 3],
    'Total': [18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18],
    'Compliance': [94.4, 55.6, 61.1, 100, 94.4, 100, 83.3, 83.3, 33.3, 38.9, 16.7]
})

# PAGE: EXECUTIVE SUMMARY
if page == "Executive Summary":
    st.markdown('<div class="main-header">🏫 Comprehensive Crèche Profiling Report</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Development of Crèche Profiles in Bundu Block, Ranchi District, Jharkhand</div>', unsafe_allow_html=True)
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Total Crèches</div>
            <div class="metric-value">18</div>
            <div class="metric-label">Operational Units</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Total Enrollment</div>
            <div class="metric-value">225</div>
            <div class="metric-label">Children (52.6% coverage)</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Nutrition Compliance</div>
            <div class="metric-value">95-100%</div>
            <div class="metric-label">Exemplary Standard</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Eligible Children</div>
            <div class="metric-value">428</div>
            <div class="metric-label">Total Target Population</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Research Objective
    st.subheader("📋 Research Objective")
    st.info("""
    **Broad Objective:** To develop comprehensive profiles of crèches in Bundu Block by documenting their 
    location, enrollment, infrastructure, and resources, supported with visual documentation.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Key Research Questions")
        st.markdown("""
        1. **Geographic Analysis:** What are the locations and accessibility conditions?
        2. **Enrollment Patterns:** What do demographic profiles reveal?
        3. **Infrastructure Status:** What is the condition of facilities and resources?
        4. **Documentation:** What gaps exist in records and service provision?
        """)
    
    with col2:
        st.markdown("### 📊 Study Design")
        st.markdown("""
        - **Design:** Cross-sectional descriptive study
        - **Sampling:** Census approach (all 18 crèches)
        - **Framework:** ICDS guidelines
        - **Tools:** Google Forms, GPS mapping, structured checklists
        - **Quality:** Multiple data sources, daytime visits, standardized assessment
        """)
    
    # Key Findings
    st.markdown("---")
    st.subheader("🔍 Key Findings at a Glance")
    
    findings_col1, findings_col2, findings_col3 = st.columns(3)
    
    with findings_col1:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**📍 Enrollment Coverage**")
        st.markdown("- **52.6%** enrollment rate")
        st.markdown("- **203** eligible children not enrolled")
        st.markdown("- **12.5** average children per crèche")
        st.markdown("- **Range:** 6-16 children per crèche")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with findings_col2:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**🏗️ Infrastructure Status**")
        st.markdown("- **56-100%** adequacy range")
        st.markdown("- **Critical WASH gaps** identified")
        st.markdown("- Only **16.7%** have toilets")
        st.markdown("- Only **33.3%** have water supply")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with findings_col3:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**🍽️ Nutrition Services**")
        st.markdown("- **95-100%** compliance rate")
        st.markdown("- **3 meals** daily (Sattu, Khichdi, Suji)")
        st.markdown("- **6 eggs** per child weekly")
        st.markdown("- **85.8%** children in normal range")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Conceptual Framework Visualization
    # --------------------------------------------
# Conceptual Framework – Top to Bottom Flowchart
# --------------------------------------------
    st.markdown("---")
    st.subheader("🧭 Conceptual Framework — Step-by-Step Overview")

    framework = """
digraph G {
    rankdir=TB;  // Top to Bottom layout
    graph [pad="0.4", nodesep="0.7", ranksep="0.8"];
    node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=11, color="#444444"];

    Inputs [label="1️⃣ Inputs\\n(Location, GPS, Registers, Tools)", fillcolor="#d7e3fc", color="#1f4788"];
    Assessment [label="2️⃣ Assessment\\n(Infrastructure, WASH, Nutrition, Resources)", fillcolor="#e2cfea", color="#764ba2"];
    Analysis [label="3️⃣ Analysis\\n(Enrollment patterns, Gaps, Trends)", fillcolor="#fff3cd", color="#c48a00"];
    Recommendations [label="4️⃣ Recommendations\\n(Solutions & Convergence Actions)", fillcolor="#d1e7dd", color="#198754"];
    Monitoring [label="5️⃣ Monitoring & Feedback\\n(Reviews, Photos, Updates)", fillcolor="#f8d7da", color="#b02a37"];
    Outcomes [label="6️⃣ Outcomes\\n(Improved Access, Coverage, Quality)", fillcolor="#cfe2ff", color="#0d6efd"];

    Inputs -> Assessment -> Analysis -> Recommendations -> Monitoring -> Outcomes;
}
"""
    st.graphviz_chart(framework, use_container_width=True)

    st.info(
    """
**Framework Summary:**

1. **Inputs** — data collected from registers, GPS, and tools.  
2. **Assessment** — examine crèche infrastructure, WASH, and human resources.  
3. **Analysis** — study gaps, patterns, and influencing factors.  
4. **Recommendations** — design targeted and convergent actions.  
5. **Monitoring & Feedback** — regular supervision and data-based improvements.  
6. **Outcomes** — better access, higher enrollment, improved service quality.
"""
)

    
    # Critical Insights
    st.markdown("---")
    st.subheader("💡 Critical Insights")
    
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("""
    **Distance as Key Predictor:** Distance emerges as the single most significant predictor of enrollment, 
    affecting **44%** of non-enrolled eligible children.
    
    **Correlation Analysis:**
    - Distance vs. Enrollment: **r = -0.72** (strong negative correlation)
    - Infrastructure vs. Enrollment: **r = +0.68** (strong positive correlation)
    - Supervisor Visits vs. Attendance: **r = +0.59** (moderate positive correlation)
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# PAGE: GEOGRAPHIC MAPPING
elif page == "Geographic Mapping":
    st.markdown('<div class="main-header">🗺️ Geographic Distribution Analysis</div>', unsafe_allow_html=True)
    
    # Embedded Map
    st.subheader("📍 Interactive Crèche Location Map")
    st.markdown("""
    The map below shows the spatial distribution of all 18 crèches across Bundu Block. 
    Reference point: Bundu CRECHE office coordinates.
    """)
    
    st.components.v1.html(
        '<iframe src="https://www.google.com/maps/d/embed?mid=1vgl21s77ME43aCEqIDZqmGqJ36C3heA&ehbc=2E312F" width="100%" height="600"></iframe>', 
        height=600
    )
    
    st.markdown("---")
    
    # Gram Panchayat Distribution
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📊 Distribution by Gram Panchayat")
        gp_data = pd.DataFrame({
            'Gram Panchayat': ['Humta', 'Tunju', 'Baruhatu', 'Edilhatu', 'Others'],
            'Crèches': [4, 2, 2, 3, 7],
            'Avg Distance (km)': [3.2, 4.1, 2.8, 3.5, 5.0]
        })
        
        fig = px.bar(gp_data, x='Gram Panchayat', y='Crèches', 
                     title='Number of Crèches by Gram Panchayat',
                     color='Crèches', color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(gp_data, use_container_width=True)
    
    with col2:
        st.subheader("📏 Distance from Block HQ (Bundu)")
        distance_data = pd.DataFrame({
            'Crèche': ['Tilaimarcha', 'Humta', 'Bodkolma', 'Others', 'Lohahatu'],
            'Distance (km)': [8, 12, 14, 18, 22],
            'Category': ['Nearest', 'Mid-Range', 'Mid-Range', 'Average', 'Farthest']
        })
        
        fig = px.scatter(distance_data, x='Distance (km)', y='Crèche', 
                        size='Distance (km)', color='Category',
                        title='Distance Analysis from Block Headquarters',
                        size_max=30)
        st.plotly_chart(fig, use_container_width=True)
    
    # Accessibility Analysis
    st.markdown("---")
    st.subheader("🚶 Hamlet-wise Accessibility Index")
    
    accessibility_data = pd.DataFrame({
        'Category': ['High (≤1 km)', 'Moderate (1-2 km)', 'Low (>2 km)'],
        'Crèches': [6, 8, 4],
        'Enrollment Rate': ['75%+', '50-65%', '<40%'],
        'Impact': [75, 57.5, 40]
    })
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure(data=[
            go.Bar(name='Number of Crèches', x=accessibility_data['Category'], 
                   y=accessibility_data['Crèches'], marker_color='#667eea'),
            go.Bar(name='Enrollment Impact (%)', x=accessibility_data['Category'], 
                   y=accessibility_data['Impact'], marker_color='#764ba2')
        ])
        fig.update_layout(barmode='group', title='Accessibility vs Enrollment Impact')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("### Key Insight")
        st.markdown("""
        **Distance is the #1 barrier:**
        - 44% of non-enrollment due to distance
        - High accessibility = 75%+ enrollment
        - Low accessibility = <40% enrollment
        - 8 km to 22 km range from HQ
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# PAGE: ENROLLMENT ANALYSIS
elif page == "Enrollment Analysis":
    st.markdown('<div class="main-header">👶 Enrollment Pattern Analysis</div>', unsafe_allow_html=True)
    
    # Overall Statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Eligible", "428", help="Total children identified as eligible")
    with col2:
        st.metric("Enrolled", "225", delta="52.6%", delta_color="normal")
    with col3:
        st.metric("Not Enrolled", "203", delta="-47.4%", delta_color="inverse")
    with col4:
        st.metric("Avg per Crèche", "12.5", help="Average enrollment per crèche")
    
    st.markdown("---")
    
    # Enrollment by Crèche
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📊 Enrollment Rate by Crèche")
        fig = px.bar(creche_data.sort_values('Enrollment_Rate', ascending=True), 
                     x='Enrollment_Rate', y='Crèche', 
                     orientation='h',
                     color='Enrollment_Rate',
                     color_continuous_scale='RdYlGn',
                     title='Enrollment Coverage Across 18 Crèches',
                     labels={'Enrollment_Rate': 'Enrollment Rate (%)'})
        fig.add_vline(x=52.6, line_dash="dash", line_color="red", 
                      annotation_text="Block Average: 52.6%")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🏆 Performance Categories")
        st.markdown("""
        **Excellent (≥70%)**
        - Aamjoda: 100%
        - Madhukama: 76.2%
        - Tilaimarcha: 76.5%
        - Humta: 73.7%
        - Omanburu: 73.3%
        - Baruhatu: 70.0%
        
        **Needs Support (<50%)**
        - Lohahatu: 25.0%
        - Gitildih: 23.1%
        - Labga: 39.3%
        - Arradih: 40.0%
        """)
    
    # Enrollment Barriers
    st.markdown("---")
    st.subheader("🚧 Barrier Analysis: Why 203 Children Not Enrolled")
    
    barrier_data = pd.DataFrame({
        'Barrier': ['Distance', 'Parental Reluctance', 'Economic Factors', 
                    'Misconceptions', 'Seasonal Migration', 'Unknown'],
        'Percentage': [44.3, 18.2, 11.8, 9.9, 7.9, 7.9],
        'Count': [90, 37, 24, 20, 16, 16]
    })
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig = px.pie(barrier_data, values='Percentage', names='Barrier',
                     title='Distribution of Non-Enrollment Reasons',
                     color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar(barrier_data, x='Barrier', y='Count',
                     title='Number of Children Affected by Each Barrier',
                     color='Count', color_continuous_scale='Reds')
        st.plotly_chart(fig, use_container_width=True)
    
    # Case Study
    st.markdown("---")
    st.subheader("📖 Case Study: Gitildih Crèche")
    
    st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Eligible Children", "30")
    with col2:
        st.metric("Enrolled", "9", delta="30%")
    with col3:
        st.metric("Gap", "21 children", delta_color="inverse")
    
    st.markdown("""
    **Primary Barriers:**
    - Cultural misconceptions about institutional feeding
    - Distance from farthest hamlet: 2.3 km
    - Belief that "crèche feeds too much"
    - "Evil eye will affect children" superstition
    - "Children cannot digest all that food" myth
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Distance Impact
    st.markdown("---")
    st.subheader("📏 Impact of Distance on Enrollment")
    
    distance_impact = creche_data.groupby('Distance_Category').agg({
        'Enrollment_Rate': 'mean',
        'Crèche': 'count'
    }).reset_index()
    distance_impact.columns = ['Distance Category', 'Avg Enrollment Rate', 'Number of Crèches']
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=distance_impact['Distance Category'], 
                         y=distance_impact['Avg Enrollment Rate'],
                         name='Enrollment Rate', marker_color='#667eea'))
    fig.add_trace(go.Scatter(x=distance_impact['Distance Category'], 
                             y=distance_impact['Number of Crèches'],
                             name='Crèches', mode='lines+markers', 
                             marker_color='#ffc107', yaxis='y2'))
    fig.update_layout(
        title='Distance Category vs Enrollment Performance',
        yaxis=dict(title='Enrollment Rate (%)'),
        yaxis2=dict(title='Number of Crèches', overlaying='y', side='right')
    )
    st.plotly_chart(fig, use_container_width=True)

# PAGE: INFRASTRUCTURE PROFILE
elif page == "Infrastructure Profile":
    st.markdown('<div class="main-header">🏗️ Infrastructure Profiling</div>', unsafe_allow_html=True)
    
    st.subheader("📋 Comprehensive Infrastructure Matrix")
    
    # Infrastructure Compliance Chart
    fig = px.bar(infrastructure_data, 
                 x='Compliance', 
                 y='Component',
                 orientation='h',
                 color='Compliance',
                 color_continuous_scale=['#dc3545', '#ffc107', '#28a745'],
                 title='Infrastructure Compliance Rates (%)',
                 labels={'Compliance': 'Compliance Rate (%)'},
                 text='Compliance')
    
    fig.add_vline(x=70, line_dash="dash", line_color="orange", 
                  annotation_text="Acceptable Threshold: 70%")
    fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed Infrastructure Table
    st.markdown("---")
    st.subheader("📊 Detailed Infrastructure Status")
    
    infra_detail = pd.DataFrame({
        'Component': ['Electricity', 'Lighting', 'Ventilation (Fans)', 'Windows', 'Natural Light',
                      'Fencing', 'Separate Kitchen', 'Sleeping Corner', 'Water Supply',
                      'Water Purification', 'Toilet Facility'],
        'Requirement': ['Grid/solar power', 'Functional tube light/bulb', 'Functional fans',
                        'At least one window', 'Adequate natural light', 'Boundary protection',
                        'Kitchen away from play area', 'Designated rest area', 'Accessible clean water',
                        'Functional purifier', 'Child-friendly toilet'],
        'Available': [17, 10, 11, 18, 17, 18, 15, 15, 6, 7, 3],
        'Total': [18, 18, 18, 18, 18, 18, 18, 18, 18, 18, 18],
        'Compliance %': [94.4, 55.6, 61.1, 100, 94.4, 100, 83.3, 83.3, 33.3, 38.9, 16.7],
        'Gap Analysis': ['1 crèche lacks power (Madhukama)', '6 have no lighting; 2 non-functional',
                         '4 lack fans; 3 non-functional', 'Fully compliant ✓',
                         '1 crèche lacks natural light (Chaduwada)', 'All have fencing ✓',
                         '3 lack separation', '3 lack dedicated space',
                         'CRITICAL: 12 bring from outside', 'CRITICAL: 9 lack purification',
                         'CRITICAL: 15 lack toilets']
    })
    
    st.dataframe(infra_detail, use_container_width=True, height=450)
    
    # WASH Crisis Visualization
    st.markdown("---")
    st.subheader("🚨 WASH Infrastructure Crisis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("### 💧 Water Supply")
        st.markdown("**Only 33.3% compliant**")
        st.markdown("- ✅ 6 crèches have water")
        st.markdown("- ❌ 12 bring from outside")
        st.markdown("- Caregivers walk long distances")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("### 🧼 Water Purification")
        st.markdown("**Only 38.9% compliant**")
        st.markdown("- ✅ 7 have purifiers")
        st.markdown("- ❌ 9 lack purification")
        st.markdown("- Health risk concern")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("### 🚽 Toilet Facilities")
        st.markdown("**Only 16.7% compliant**")
        st.markdown("- ✅ 3 have toilets")
        st.markdown("- ❌ 15 rely on open defecation")
        st.markdown("- Urgent intervention needed")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Infrastructure Categories
    st.markdown("---")
    st.subheader("📈 Infrastructure Performance Categories")
    
    infra_categories = pd.DataFrame({
        'Category': ['Excellent (≥90%)', 'Good (70-89%)', 'Poor (50-69%)', 'Critical (<50%)'],
        'Components': [
            'Windows (100%), Fencing (100%), Electricity (94.4%), Natural Light (94.4%)',
            'Separate Kitchen (83.3%), Sleeping Corner (83.3%)',
            'Ventilation (61.1%), Lighting (55.6%)',
            'Water Supply (33.3%), Water Purification (38.9%), Toilets (16.7%)'
        ],
        'Count': [4, 2, 2, 3]
    })
    
    fig = px.pie(infra_categories, values='Count', names='Category',
                 title='Distribution of Infrastructure Components by Performance',
                 color_discrete_sequence=['#28a745', '#ffc107', '#fd7e14', '#dc3545'])
    st.plotly_chart(fig, use_container_width=True)
    
    # Field Observations
    st.markdown("---")
    st.subheader("👁️ Field Observations")
    
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("""
    **Hygiene Challenges Observed:**
    - Only Baredih crèche observed using face wipes properly
    - Other crèches struggle with partial face wiping due to high child-to-caregiver ratio
    - Caregivers claim to use soap for handwashing, but observation shows inconsistency
    - Quote: *"Yes they clean hands with water... not with soap (observed). But they said they do it. So sometimes yes, sometimes no."*
    
    **Structural Issues:**
    - Several crèches in mud floor structures (Humta, Gitildih)
    - Humta quote: *"Have built this crèche inside a mud house, since there are hardly any pakka houses in the village"*
    - Ground-level mirrors identified as falling hazards
    - Mixed age groups (Anganwadi + crèche children) affecting space and age-appropriate care
    
    **Model Example:**
    - **Tilaimarcha** is the ONLY crèche with complete WASH facilities
    - Should be used as replication model for other crèches
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# PAGE: RESOURCE INVENTORY
elif page == "Resource Inventory":
    st.markdown('<div class="main-header">📦 Resource Inventory Analysis</div>', unsafe_allow_html=True)
    
    # Human Resources
    st.subheader("👥 Human Resource Capacity")
    
    col1, col2 = st.columns(2)
    
    with col1:
        hr_data = pd.DataFrame({
            'Parameter': ['Caregivers per Crèche', 'Caregiver Presence', 'Supervisor-to-Crèche Ratio'],
            'Standard': ['2', 'Both Present', '1:10'],
            'Actual': ['2', '17/18', '1:9 avg'],
            'Compliance': ['100%', '94.4%', '100%']
        })
        st.dataframe(hr_data, use_container_width=True)
        
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("""
        **Supervisor Coverage:**
        - **Santoshi Devi:** 10 crèches (Humta, Gitildih, Madhukama, Omanburu, Labga, Chaduwada, Reda, etc.)
        - **Sandeep Kumar Munda:** 8 crèches (Tunju, Baruhatu, Edilhatu, Tilaimarcha, etc.)
        
        **Staff Commitment:**
        - High caregiver dedication despite challenges
        - Family-like relationships with community
        - Strong emotional connection with children
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🎯 Caregiver Challenges")
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("""
        **Staffing Concerns:**
        - Humta caregivers: *"Only two hands"* to manage many children
        - Limited space compounds the challenge
        - High child-to-caregiver ratios limit enrollment capacity
        
        **Safety Issues:**
        - Reports of caregivers being physically beaten
        - Serious workplace safety and dignity concerns
        - Need for zero-tolerance violence policy
        - Urgent need for confidential grievance mechanisms
        
        **Resource Needs:**
        - Additional staffing assessment required
        - Load assessment on high enrollment days
        - Support groups for caregiver protection
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Material Resources
    st.markdown("---")
    st.subheader("🧰 Material Resource Status")
    
    material_data = pd.DataFrame({
        'Category': ['Cooking', 'Hygiene', 'Safety', 'Learning', 'Measurement'],
        'Items': ['Smokeless chulha, utensils, containers', 'Soap, buckets, cleaning supplies',
                  'First aid kits, medicine boxes', 'Toys, durries, mosquito nets',
                  'Weighing scales, stadiometers'],
        'Availability': [18, 18, 18, 16, 3],
        'Total': [18, 18, 18, 18, 18],
        'Compliance %': [100, 100, 100, 88.9, 16.7],
        'Replacement Needed': [0, 0, 0, 7, 'Rotated']
    })
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = px.bar(material_data, x='Category', y='Compliance %',
                     title='Material Resource Availability by Category',
                     color='Compliance %',
                     color_continuous_scale='RdYlGn',
                     text='Compliance %')
        fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("### Critical Gap")
        st.markdown("""
        **Learning Resources:**
        - Only 1/18 crèches made new toys this month
        - Weak local material innovation
        - 7/18 need replacement toys
        
        **Measurement Tools:**
        - Only 3 crèches have dedicated equipment
        - Shared/rotated weighing scales
        - Delays in monitoring
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.dataframe(material_data, use_container_width=True)
    
    # Nutrition Services
    st.markdown("---")
    st.subheader("🍽️ Nutrition Service Delivery (Exemplary Performance)")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 📅 Daily Meal Schedule (100% Compliance)")
        meal_schedule = pd.DataFrame({
            'Time': ['9:30 - 10:00 AM', '12:00 - 1:00 PM', '3:00 - 3:30 PM'],
            'Menu': ['Sattu/Chura + Gud', 'Khichdi + Egg', 'Suji/Daliya'],
            'Status': ['✓ 100%', '✓ 100%', '✓ 100%']
        })
        st.dataframe(meal_schedule, use_container_width=True)
        
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("""
        **Nutritional Compliance:**
        - ✅ Weekly Egg Provision: 6 per child (100%)
        - ✅ Extra Oil for Malnourished: 1.5 tsp (100%)
        - ✅ Active Feeding Support: 100%
        - ✅ Three balanced meals daily: 100%
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📊 Nutritional Status of Children (n=225)")
        nutrition_data = pd.DataFrame({
            'Status': ['Normal', 'Moderately Underweight', 'Severely Underweight', 'Red Flag Children'],
            'Percentage': [85.8, 23.1, 13.3, 12.4],
            'Count': [193, 52, 30, 28]
        })
        
        fig = px.pie(nutrition_data, values='Count', names='Status',
                     title='Distribution of Nutritional Status',
                     color_discrete_sequence=['#28a745', '#ffc107', '#fd7e14', '#dc3545'])
        st.plotly_chart(fig, use_container_width=True)
        
        st.info("**Note:** 85.8% of children in normal nutritional range demonstrates effective feeding program despite infrastructure challenges")

# PAGE: PERFORMANCE DASHBOARD
elif page == "Performance Dashboard":
    st.markdown('<div class="main-header">📈 Performance Dashboard</div>', unsafe_allow_html=True)
    
    # Attendance Analysis
    st.subheader("📅 Attendance Pattern Analysis")
    
    attendance_data = pd.DataFrame({
        'Level': ['High Consistency (>80%)', 'Moderate (60-80%)', 'Low (<60%)'],
        'Crèches': [7, 6, 5],
        'Percentage': [38.9, 33.3, 27.8]
    })
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig = px.pie(attendance_data, values='Crèches', names='Level',
                     title='Distribution of Attendance Consistency',
                     color_discrete_sequence=['#28a745', '#ffc107', '#dc3545'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("### 🎯 Attendance Insights")
        st.markdown("""
        **Key Findings:**
        - 38.9% crèches have >80% daily attendance
        - 27.8% struggle with <60% attendance
        - Attendance directly correlated with:
          - Proximity to habitation
          - Play-based learning activities
          - Structured daily routines
        
        **Best Practices Impact:**
        - Crèches with circle time, storytelling, toys
        - Report 11-18% higher attendance
        - Daily activities boost engagement
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Case Study: Humta Crèche
    st.markdown("---")
    st.subheader("🏆 Model Case Study: Humta Crèche")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Enrollment", "19 children")
    with col2:
        st.metric("Avg Daily Attendance", "16 children")
    with col3:
        st.metric("Attendance Rate", "84%", delta="High")
    with col4:
        st.metric("Ranking", "#1", delta="Best in Block")
    
    st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
    st.markdown("""
    **Special Practices at Humta:**
    - ✨ Morning prayer and group activity every day
    - 👑 Rotational "Day Leader" system (children take turns)
    - 🤝 Strong caregiver-parent rapport building
    - 📖 Daily storytelling sessions
    - 🎨 Structured circle time activities
    
    **Observation Quote:**
    *"Humta crèche demonstrates how structured routine, caregiver enthusiasm, and visible parental 
    engagement can convert enrollment into regular participation."*
    
    **Result:** Highest attendance rate (84%) among all 18 crèches in Bundu Block
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Correlation Analysis
    st.markdown("---")
    st.subheader("📊 Enrollment-Outcome Correlation Analysis")
    
    correlation_data = pd.DataFrame({
        'Variable': ['Distance vs. Enrollment', 'Infrastructure vs. Enrollment', 'Supervisor Visits vs. Attendance'],
        'r-value': [-0.72, 0.68, 0.59],
        'Strength': ['Strong Negative', 'Strong Positive', 'Moderate Positive'],
        'Interpretation': [
            'Longer distance = Lower enrollment',
            'Better infrastructure = Higher enrollment',
            'More visits = Better attendance'
        ]
    })
    
    fig = go.Figure(data=[
        go.Bar(x=correlation_data['Variable'], 
               y=correlation_data['r-value'],
               marker_color=['#dc3545', '#28a745', '#ffc107'],
               text=correlation_data['r-value'],
               textposition='outside')
    ])
    fig.update_layout(title='Statistical Correlations: Key Predictors of Success',
                      yaxis_title='Correlation Coefficient (r)',
                      yaxis=dict(range=[-1, 1]))
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    st.plotly_chart(fig, use_container_width=True)
    
    st.dataframe(correlation_data, use_container_width=True)
    
    # Comparative Performance
    st.markdown("---")
    st.subheader("🎭 Comparative Performance Profiles")
    
    performance_categories = pd.DataFrame({
        'Category': ['Model Crèches (≥90%)', 'Satisfactory (70-89%)', 'Needs Support (<70%)'],
        'Criteria': [
            'Complete infrastructure, >70% enrollment, >80% attendance',
            'Minor gaps in WASH or enrollment',
            'Infrastructure or attendance gaps'
        ],
        'Crèches': [
            'Tilaimarcha, Humta',
            'Madhukama, Omanburu, Aamjoda, Baruhatu',
            'Gitildih, Labga, Lohahatu, Banaburu'
        ],
        'Count': [2, 4, 4]
    })
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        fig = px.pie(performance_categories, values='Count', names='Category',
                     title='Crèche Performance Distribution',
                     color_discrete_sequence=['#28a745', '#ffc107', '#dc3545'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.dataframe(performance_categories[['Category', 'Criteria', 'Crèches']], 
                     use_container_width=True, height=300)
    
    # Enrollment vs Infrastructure Comparison
    st.markdown("---")
    st.subheader("🔗 High vs Low Enrollment: Key Differences")
    
    comparison_data = pd.DataFrame({
        'Variable': ['Infrastructure Adequacy', 'Distance from Habitation', 
                     'Learning/Play Resources', 'Supervisor Visit Frequency', 
                     'Caregiver Training Recency'],
        'High Enrollment (≥70%)': ['80-100%', '<1.5 km avg', 'Available', 'Weekly', 'Within 6 months'],
        'Low Enrollment (<50%)': ['40-60%', '>2 km avg', 'Often absent', 'Fortnightly/monthly', '>1 year ago']
    })
    
    st.dataframe(comparison_data, use_container_width=True)
    
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("""
    **Key Inference:**
    The combined presence of adequate infrastructure, regular supervision, and shorter distance to habitation 
    significantly predicts higher enrollment and attendance. No single factor works in isolation.
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Supervision Quality
    st.markdown("---")
    st.subheader("👁️ Supervision and Monitoring")
    
    col1, col2 = st.columns(2)
    
    with col1:
        monitoring_data = pd.DataFrame({
            'Type': ['Block-level Visit', 'Supervisor Visit', 'Foundation Partner Visit', 'Photo Documentation'],
            'Frequency': ['Monthly', 'Weekly (avg)', 'Fortnightly', 'Periodic'],
            'Quality': ['✓ Documentation maintained', '✓ Joint monitoring in 6', '✓ Standard checklist', '✓ Stored at block']
        })
        st.dataframe(monitoring_data, use_container_width=True)
    
    with col2:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("### 📝 Field Observations")
        st.markdown("""
        - Supervisors use structured checklists in 90% visits
        - Feedback sessions held after each round
        - Red-flag children documentation shared
        - Exemplary record-keeping: Tilaimarcha, Humta
        
        **Concern:**
        - Supervisor hesitant for unannounced visits
        - Fears notification compromises observation quality
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# PAGE: CHALLENGES & RECOMMENDATIONS
elif page == "Challenges & Recommendations":
    st.markdown('<div class="main-header">⚠️ Challenges & Recommendations</div>', unsafe_allow_html=True)
    
    # Three Main Domains
    tabs = st.tabs(["🗺️ Location & Infrastructure", "👶 Enrollment & Community", "💧 WASH Infrastructure"])
    
    with tabs[0]:
        st.subheader("Location & Mapping Challenges")
        
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("""
        ### 🚨 Key Issues Identified
        
        **Geographic Challenges:**
        - Peripheral crèches have varied infrastructure needs
        - Equipment rotation across 3-4 crèches delays monitoring
        - Several crèches in mud floor structures (Humta, Gitildih)
        - Mixed age groups (Anganwadi + crèche) hinder age-appropriate care
        
        **Safety Concerns:**
        - Ground-level mirrors identified as falling hazards
        - Mud structures pose hygiene challenges
        
        **Data & Monitoring Gaps:**
        - Immunization data scattered (ASHA workers, parents, Anganwadi)
        - No centralized tracking system
        - Supervisor reluctant for unannounced visits
        - Equipment allocation not standardized
        
        **Quote from Field:**
        *"Have built this crèche inside a mud house, since there are hardly any pakka houses in the village."* - Humta
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
        st.markdown("""
        ### ✅ Recommendations
        
        **1. Resource Mapping**
        - Create comprehensive inventory of facility types (water, sanitation, lighting)
        - Develop village-level infrastructure maps
        - Identify convergence opportunities
        
        **2. Safety Audit**
        - Move ground mirrors to wall-mounted positions
        - Conduct comprehensive health & safety audits
        - Prioritize structural improvements for mud-floor crèches
        
        **3. Monitoring Systems**
        - Implement quarterly compliance audits
        - Introduce unannounced site visits (30% of visits)
        - Develop supervisor accountability framework
        - Consider travel stipends for remote visits
        
        **4. Data Integration**
        - Link crèche records with ASHA immunization data
        - Create centralized digital tracking system
        - Standardize documentation formats
        
        **5. Equipment Management**
        - Fixed allocation and rotation schedules
        - Prevent downtime through better planning
        - Ensure 1:1 equipment per crèche for critical items
        
        **6. Space Management**
        - Clarify crèche vs Anganwadi spatial boundaries
        - Age-appropriate segregation protocols
        
        **Way Forward:**
        Use Tilaimarcha as replication model for scaling successful practices
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tabs[1]:
        st.subheader("Enrollment & Community Engagement Challenges")
        
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("""
        ### 🚨 Key Issues Identified
        
        **Cultural Barriers (Primary Concern):**
        - *"Crèche feeds too much"* - parental belief
        - *"The evil eye will affect them"* - superstition
        - *"Children cannot digest all that food"* - misconception
        - Traditional beliefs cause 18.2% non-enrollment
        
        **Staffing & Safety:**
        - Caregivers managing with *"only two hands"*
        - Limited space restricts enrollment capacity
        - **CRITICAL:** Reports of caregivers being physically beaten
        - Serious workplace safety and dignity concerns
        
        **Positive Factors:**
        - High caregiver commitment and affection
        - Deep family-like community relationships
        - Trust exists but needs channeling
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
        st.markdown("""
        ### ✅ Recommendations
        
        **1. Community Outreach (Priority)**
        - Launch culturally sensitive awareness campaigns
        - Use ASHA workers for myth-busting about nutrition
        - Address specific beliefs through evidence
        - Conduct village-level health education sessions
        
        **2. Demonstration Strategy**
        - Showcase visible child health improvements
        - Use before-after growth monitoring data
        - Create success story testimonials from parents
        - Organize open house days for skeptical families
        
        **3. Parental Involvement**
        - Create parent-caregiver dialogue forums
        - Involve parents in crèche governance models
        - Build ownership through participation
        - Monthly parent meetings (currently 72.2%, target 100%)
        
        **4. Trust-Building**
        - Leverage caregivers' existing community connections
        - Implement peer-to-peer outreach programs
        - Use satisfied parents as ambassadors
        
        **5. Caregiver Safety (URGENT)**
        - **Zero-tolerance policy against violence**
        - Establish confidential grievance mechanisms
        - Fast-track complaint filing systems
        - Create caregiver support groups
        - Legal protection framework
        - Immediate intervention protocols
        
        **6. Staffing Assessment**
        - Conduct load assessment on high enrollment days
        - Evaluate child-to-caregiver ratios
        - Consider additional staff for high-demand crèches
        - Ensure 1:10 ratio maintained
        
        **Way Forward:**
        Prioritize culturally sensitive communication over infrastructure-only approaches. 
        Build enrollment through demonstrated outcomes and community testimonials.
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tabs[2]:
        st.subheader("WASH Infrastructure Crisis")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Water Supply", "33.3%", delta="-66.7%", delta_color="inverse")
        with col2:
            st.metric("Water Purification", "38.9%", delta="-61.1%", delta_color="inverse")
        with col3:
            st.metric("Toilet Facilities", "16.7%", delta="-83.3%", delta_color="inverse")
        
        st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
        st.markdown("""
        ### 🚨 Critical WASH Gaps
        
        **Water Supply Crisis:**
        - Only 6/18 crèches have reliable water connections
        - Caregivers fetch water from distant locations
        - Impacts hygiene practices and meal preparation
        
        **Sanitation Emergency:**
        - Only 3/18 crèches have functioning toilets
        - 15 crèches rely on open defecation
        - Major health and dignity concern
        
        **Hygiene Gaps:**
        - Only Baredih crèche uses face wipes properly
        - Inconsistent handwashing with soap
        - High child-to-caregiver ratio limits hygiene practices
        - Field observation: *"Yes they clean hands with water... not with soap (observed)"*
        
        **Structural Reality:**
        - Mud floors make cleaning difficult
        - Village-level infrastructure gaps mirror crèche issues
        - Cannot solve what villages lack
        
        **Quote:**
        *"Floor is of mud, what is actually observed is it very difficult for the two crèche 
        caregivers to cater these many children... they can cater too with their two hands."*
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
        st.markdown("""
        ### ✅ Phased Recommendations
        
        **SHORT-TERM (0-3 months) - ₹13,500 per crèche**
        - Collaborate with Swachh Bharat Mission for pre-planned toilets
        - Set up temporary sanitation areas
        - Repair all non-functional light fixtures
        - Provide immediate hygiene kits (soap, buckets, wipes)
        - Fix water purification systems in 9 crèches
        
        **MEDIUM-TERM (3-12 months)**
        - Construct child-friendly toilets at 15 crèches
        - Connect water supply through Jal Jeevan Mission
        - Use MGNREGA for construction labor/materials
        - Install functional water purifiers
        - Upgrade mud floors to pakka structures (priority: Humta, Gitildih)
        
        **LONG-TERM (Sustainability)**
        - Community-owned maintenance models
        - Village-level WASH infrastructure convergence
        - Regular maintenance training for caregivers
        - PRI involvement in oversight
        
        **CONVERGENCE STRATEGY**
        Link crèche improvements with:
        - **Jal Jeevan Mission** → Water supply
        - **Swachh Bharat Mission** → Sanitation
        - **MGNREGA** → Labor and materials
        - **ICDS** → Nutrition and child development
        - **Health Department** → Hygiene monitoring
        
        **Critical Principle:**
        Address WASH through multi-scheme convergence. Crèches cannot solve what villages lack—
        prioritize systemic solutions over isolated interventions.
        
        **Model for Replication:**
        Use **Tilaimarcha** (only crèche with complete WASH) as blueprint
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Overall Challenges Summary
    st.markdown("---")
    st.subheader("📊 Challenge Impact Matrix")
    
    challenge_matrix = pd.DataFrame({
        'Domain': ['Accessibility', 'WASH Infrastructure', 'Learning Resources', 
                   'Community Awareness', 'Data Systems'],
        'Specific Issue': [
            'Distant hamlets (2-3 km from centre)',
            'Lack of toilets and clean water',
            'Inadequate age-appropriate materials',
            'Myths about institutional feeding',
            'Manual registers only'
        ],
        'Impact': [
            'Lower enrollment and attendance',
            'Health risk, hygiene issues',
            'Reduced engagement',
            'Low trust',
            'Weak real-time tracking'
        ],
        'Priority': ['High', 'Critical', 'Medium', 'High', 'Medium'],
        'Estimated Cost': ['Infrastructure dependent', '₹13,500 per crèche', '₹5,000 per crèche', 
                          'Program cost', 'Digital system']
    })
    
    st.dataframe(challenge_matrix, use_container_width=True)

# PAGE: DETAILED CRÈCHE PROFILES
elif page == "Detailed Crèche Profiles":
    st.markdown('<div class="main-header">🏫 Detailed Crèche Profiles</div>', unsafe_allow_html=True)
    
    st.markdown("""
    Explore individual crèche profiles with enrollment, infrastructure, and performance metrics. 
    Select a crèche from the dropdown to view detailed information.
    """)
    
    # Crèche Selection
    selected_creche = st.selectbox(
        "Select Crèche",
        creche_data['Crèche'].tolist()
    )
    
    # Get selected crèche data
    creche_info = creche_data[creche_data['Crèche'] == selected_creche].iloc[0]
    
    # Profile Header
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Enrollment Rate", f"{creche_info['Enrollment_Rate']:.1f}%")
    with col2:
        st.metric("Enrolled Children", int(creche_info['Enrolled']))
    with col3:
        st.metric("Eligible Children", int(creche_info['Eligible']))
    with col4:
        gap = int(creche_info['Eligible'] - creche_info['Enrolled'])
        st.metric("Gap", gap, delta=f"-{gap}", delta_color="inverse")
    
    st.markdown("---")
    
    # Detailed Information
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📍 Location Details")
        st.info(f"""
        **Gram Panchayat:** {creche_info['Gram_Panchayat']}  
        **Accessibility:** {creche_info['Distance_Category']} accessibility from habitations  
        **Distance Impact:** {"High enrollment potential" if creche_info['Distance_Category'] == 'High' else "Distance barrier affects enrollment"}
        """)
        
        # Performance Category
        if creche_info['Enrollment_Rate'] >= 90:
            category = "🏆 Model Crèche"
            color = "success"
        elif creche_info['Enrollment_Rate'] >= 70:
            category = "✅ Satisfactory"
            color = "info"
        elif creche_info['Enrollment_Rate'] >= 50:
            category = "⚠️ Needs Attention"
            color = "warning"
        else:
            category = "🚨 Needs Support"
            color = "error"
        
        st.markdown(f"**Performance Category:** :{color}[{category}]")
    
    with col2:
        st.subheader("📊 Comparative Position")
        
        # Create ranking
        creche_data_sorted = creche_data.sort_values('Enrollment_Rate', ascending=False).reset_index(drop=True)
        rank = creche_data_sorted[creche_data_sorted['Crèche'] == selected_creche].index[0] + 1
        
        st.metric("Block Ranking", f"{rank} / 18")
        
        # Comparison with block average
        block_avg = 52.6
        diff = creche_info['Enrollment_Rate'] - block_avg
        st.metric("vs Block Average", f"{diff:+.1f}%", 
                 delta=f"{'Above' if diff > 0 else 'Below'} average")
    
    # Detailed Analytics
    st.markdown("---")
    st.subheader("🔍 Detailed Analytics")
    
    tab1, tab2, tab3 = st.tabs(["Enrollment Trend", "Infrastructure Status", "Recommendations"])
    
    with tab1:
        # Create enrollment visualization
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=['Enrolled', 'Not Enrolled'],
            y=[creche_info['Enrolled'], creche_info['Eligible'] - creche_info['Enrolled']],
            marker_color=['#28a745', '#dc3545'],
            text=[creche_info['Enrolled'], creche_info['Eligible'] - creche_info['Enrolled']],
            textposition='outside'
        ))
        
        fig.update_layout(
            title=f'Enrollment Status: {selected_creche}',
            yaxis_title='Number of Children',
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Comparison with other crèches
        st.markdown("#### Comparison with Similar Crèches")
        similar = creche_data[creche_data['Gram_Panchayat'] == creche_info['Gram_Panchayat']]
        
        fig2 = px.bar(similar, x='Crèche', y='Enrollment_Rate',
                      title=f'Enrollment Rates in {creche_info["Gram_Panchayat"]} GP',
                      color='Enrollment_Rate',
                      color_continuous_scale='RdYlGn')
        st.plotly_chart(fig2, use_container_width=True)
    
    with tab2:
        st.markdown("#### Infrastructure Assessment")
        
        # Specific infrastructure details based on crèche
        if selected_creche == "Tilaimarcha":
            st.success("🏆 **Model Crèche**: Complete WASH facilities available")
            st.markdown("""
            - ✅ Water supply available
            - ✅ Functional water purification
            - ✅ Child-friendly toilet
            - ✅ Electricity and lighting
            - ✅ Proper ventilation
            - ✅ Separate kitchen
            - ✅ Designated sleeping area
            """)
        elif selected_creche == "Madhukama":
            st.warning("⚠️ **Critical Gap**: No power supply")
            st.markdown("""
            - ❌ No electricity
            - ❌ No water supply on site
            - ❌ No toilet facility
            - ✅ Natural light adequate
            - ✅ Proper fencing
            """)
        elif selected_creche in ["Humta", "Gitildih"]:
            st.warning("⚠️ **Structural Concern**: Mud floor structure")
            st.markdown("""
            - ⚠️ Mud floor (hygiene challenge)
            - ❌ No toilet facility
            - ❌ Water brought from outside
            - ✅ Electricity available
            - ⚠️ Lighting needs improvement
            """)
        elif selected_creche == "Baredih":
            st.info("✅ **Hygiene Leader**: Only crèche with proper face wipe usage")
            st.markdown("""
            - ✅ Exemplary hygiene practices
            - ❌ No toilet facility
            - ❌ Water supply needs improvement
            - ✅ Good caregiver-child ratio management
            """)
        else:
            st.markdown("""
            **General Infrastructure Status:**
            - Electricity: Available (94% crèches)
            - Water Supply: Major gap (only 33% have)
            - Toilet: Critical gap (only 17% have)
            - Kitchen: Likely separated (83% compliance)
            - Fencing: Available (100% compliance)
            """)
        
        # Infrastructure scoring
        st.markdown("---")
        st.markdown("#### Estimated Infrastructure Score")
        
        # Create radar chart for infrastructure
        categories = ['Water', 'Sanitation', 'Electricity', 'Space', 'Safety']
        
        # Assign scores based on typical status
        if selected_creche == "Tilaimarcha":
            scores = [100, 100, 100, 90, 100]
        elif selected_creche == "Madhukama":
            scores = [30, 20, 0, 80, 90]
        else:
            scores = [35, 20, 90, 75, 95]
        
        fig = go.Figure(data=go.Scatterpolar(
            r=scores,
            theta=categories,
            fill='toself',
            marker_color='#667eea'
        ))
        
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            title="Infrastructure Assessment (Estimated)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown("#### Specific Recommendations")
        
        # Tailored recommendations based on performance
        if creche_info['Enrollment_Rate'] >= 90:
            st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
            st.markdown(f"""
            ### 🏆 Excellence Maintenance Plan
            
            **{selected_creche}** is a model crèche. Focus on:
            
            1. **Documentation**: Share best practices with other crèches
            2. **Mentorship**: Pair with low-performing crèches
            3. **Sustainability**: Ensure continued resource allocation
            4. **Innovation**: Pilot new early childhood activities
            5. **Community**: Strengthen parent engagement further
            
            **Use as replication model for block-wide scaling**
            """)
            st.markdown('</div>', unsafe_allow_html=True)
            
        elif creche_info['Enrollment_Rate'] >= 70:
            st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
            st.markdown(f"""
            ### ✅ Enhancement Opportunities
            
            **{selected_creche}** is performing well. To reach excellence:
            
            1. **Enrollment Push**: Target the {int(creche_info['Eligible'] - creche_info['Enrolled'])} unenrolled children
            2. **Infrastructure**: Address remaining WASH gaps
            3. **Attendance**: Implement engagement activities from Humta model
            4. **Community**: Increase parent meeting frequency
            5. **Resources**: Ensure adequate learning materials
            """)
            st.markdown('</div>', unsafe_allow_html=True)
            
        elif creche_info['Enrollment_Rate'] >= 50:
            st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
            st.markdown(f"""
            ### ⚠️ Improvement Priority Areas
            
            **{selected_creche}** needs focused intervention:
            
            1. **Accessibility**: Assess distance barriers, consider satellite location
            2. **Community Outreach**: Launch awareness campaign addressing myths
            3. **Infrastructure**: Prioritize WASH facility development
            4. **Supervision**: Increase monitoring frequency
            5. **Resources**: Provide learning materials and toys
            6. **Caregiver Support**: Training on engagement techniques
            """)
            st.markdown('</div>', unsafe_allow_html=True)
            
        else:
            st.markdown('<div class="challenge-box">', unsafe_allow_html=True)
            st.markdown(f"""
            ### 🚨 Urgent Intervention Required
            
            **{selected_creche}** requires immediate support:
            
            1. **Root Cause Analysis**: Conduct detailed assessment of barriers
            2. **Infrastructure Overhaul**: Address all WASH deficiencies (₹13,500)
            3. **Community Mobilization**: Intensive door-to-door campaigns
            4. **Accessibility**: Evaluate location viability or satellite model
            5. **Supervisor Assignment**: Dedicated weekly monitoring
            6. **Resource Allocation**: Priority equipment and material provision
            7. **Caregiver Training**: Refresher on engagement and nutrition
            
            **Target**: Achieve 50% enrollment within 3 months, 70% within 6 months
            """)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Specific barriers for this crèche
        st.markdown("---")
        st.markdown("#### Likely Enrollment Barriers")
        
        if creche_info['Distance_Category'] == 'Low':
            st.error("🚶 **Distance Barrier**: This crèche is >2 km from habitations (major barrier)")
        elif creche_info['Distance_Category'] == 'Moderate':
            st.warning("🚶 **Distance Factor**: 1-2 km from habitations (moderate barrier)")
        else:
            st.success("🚶 **Good Accessibility**: ≤1 km from habitations")
        
        # Estimated barrier breakdown
        st.markdown("**Estimated barrier distribution for unenrolled children:**")
        barrier_estimate = pd.DataFrame({
            'Barrier': ['Distance', 'Parental Reluctance', 'Economic', 'Misconceptions', 'Migration', 'Unknown'],
            'Percentage': [44.3, 18.2, 11.8, 9.9, 7.9, 7.9]
        })
        
        fig = px.pie(barrier_estimate, values='Percentage', names='Barrier',
                     title=f'Estimated Barriers at {selected_creche}',
                     color_discrete_sequence=px.colors.sequential.Reds)
        st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p><strong>Comprehensive Crèche Profiling Report</strong></p>
    <p>Bundu Block, Ranchi District, Jharkhand</p>
    <p>Prepared by: Surya Pratap Singh Gaur | TISS Mumbai | EKJUT NGO</p>
    <p style='margin-top: 1rem; font-size: 0.9rem;'>
        <em>"Bundu's crèches have strong human commitment — they now need infrastructural strength to match it."</em>
    </p>
</div>
""", unsafe_allow_html=True)