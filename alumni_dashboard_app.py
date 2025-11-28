import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import os
from datetime import datetime
import hashlib

# Page configuration
st.set_page_config(
    page_title="Alumni Network Portal",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1e40af;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #64748b;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        text-align: center;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 1.1rem;
        padding: 0.75rem 2rem;
    }
    .alumni-card {
        background: white;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .profile-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 0.5rem;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# File paths
USERS_FILE = "users.json"
ALUMNI_CSV = "alumni_master (2).csv"
JOB_HISTORY_CSV = "job_history (2).csv"

# Helper functions
def load_users():
    """Load users from JSON file"""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    """Save users to JSON file"""
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

@st.cache_data
def load_alumni_data():
    """Load alumni master data"""
    return pd.read_csv(ALUMNI_CSV)

@st.cache_data
def load_job_history():
    """Load job history data"""
    return pd.read_csv(JOB_HISTORY_CSV)

def get_static_events():
    """Get static list of events"""
    return [
        {
            'id': 1,
            'title': 'Annual Alumni Reunion 2025',
            'date': '2025-12-15',
            'time': '6:00 PM - 10:00 PM',
            'location': 'Grand Ballroom, Alumni Center',
            'type': 'Networking',
            'description': 'Join us for our annual reunion! Reconnect with old friends, make new connections, and celebrate our alumni community.',
            'capacity': 200,
            'registered': 145,
            'organizer': 'Alumni Relations Office',
            'image': '🎉'
        },
        {
            'id': 2,
            'title': 'Tech Career Fair 2025',
            'date': '2025-12-01',
            'time': '10:00 AM - 4:00 PM',
            'location': 'Student Center',
            'type': 'Career',
            'description': 'Meet recruiters from top tech companies. Open to both current students and alumni. Bring your resumes!',
            'capacity': 300,
            'registered': 278,
            'organizer': 'Career Services',
            'image': '💼'
        },
        {
            'id': 3,
            'title': 'Alumni Mentorship Program Kickoff',
            'date': '2025-11-28',
            'time': '5:30 PM - 7:30 PM',
            'location': 'Virtual Event (Zoom)',
            'type': 'Mentorship',
            'description': 'Launch of our new mentorship program connecting alumni with current students. Learn how to get involved as a mentor or mentee.',
            'capacity': 150,
            'registered': 89,
            'organizer': 'Alumni Association',
            'image': '🎯'
        },
        {
            'id': 4,
            'title': 'Entrepreneurship Workshop',
            'date': '2025-12-08',
            'time': '2:00 PM - 5:00 PM',
            'location': 'Innovation Lab, Building C',
            'type': 'Workshop',
            'description': 'Learn from successful alumni entrepreneurs. Topics include startup funding, business planning, and scaling your venture.',
            'capacity': 80,
            'registered': 72,
            'organizer': 'Business Department',
            'image': '🚀'
        },
        {
            'id': 5,
            'title': 'Holiday Mixer & Networking',
            'date': '2025-12-20',
            'time': '7:00 PM - 10:00 PM',
            'location': 'Rooftop Terrace, Alumni House',
            'type': 'Social',
            'description': 'Celebrate the holidays with fellow alumni! Enjoy food, drinks, and great conversations in a relaxed atmosphere.',
            'capacity': 120,
            'registered': 95,
            'organizer': 'Alumni Events Committee',
            'image': '🎄'
        },
        {
            'id': 6,
            'title': 'Women in Tech Panel Discussion',
            'date': '2025-11-30',
            'time': '6:00 PM - 8:00 PM',
            'location': 'Auditorium A',
            'type': 'Panel',
            'description': 'Hear from accomplished women alumni in tech industries. Q&A session and networking to follow.',
            'capacity': 200,
            'registered': 167,
            'organizer': 'Women in STEM Club',
            'image': '👩‍💻'
        },
        {
            'id': 7,
            'title': 'Alumni Golf Tournament',
            'date': '2025-12-10',
            'time': '8:00 AM - 2:00 PM',
            'location': 'Riverside Golf Club',
            'type': 'Sports',
            'description': 'Annual golf tournament for alumni. All skill levels welcome. Lunch included.',
            'capacity': 60,
            'registered': 52,
            'organizer': 'Alumni Sports League',
            'image': '⛳'
        },
        {
            'id': 8,
            'title': 'Data Science & AI Symposium',
            'date': '2025-12-05',
            'time': '9:00 AM - 5:00 PM',
            'location': 'Conference Center',
            'type': 'Conference',
            'description': 'Full-day symposium featuring alumni working in AI/ML. Keynotes, workshops, and networking opportunities.',
            'capacity': 250,
            'registered': 198,
            'organizer': 'Computer Science Department',
            'image': '🤖'
        }
    ]

def authenticate(email, password):
    """Authenticate user"""
    users = load_users()
    if email in users:
        if users[email]['password'] == hash_password(password):
            return True, users[email]
    return False, None

def register_user(full_name, email, alumni_id, password, user_type):
    """Register new user - open for both students and alumni"""
    users = load_users()
    if email in users:
        return False, "Email already registered"
    
    # For students, alumni_id can be empty or will be assigned
    if not alumni_id:
        # Generate a temporary ID for students
        alumni_id = f"STU{datetime.now().year}{len(users):05d}"
    
    users[email] = {
        'full_name': full_name,
        'alumni_id': alumni_id,
        'password': hash_password(password),
        'user_type': user_type,
        'created_at': datetime.now().isoformat()
    }
    save_users(users)
    return True, "Registration successful"

def get_alumni_profile(alumni_id):
    """Get complete alumni profile with job history"""
    alumni_df = load_alumni_data()
    job_df = load_job_history()
    
    # Get alumni basic info - handle if not found (for new students)
    alumni_records = alumni_df[alumni_df['Alumni_ID'] == alumni_id]
    
    if not alumni_records.empty:
        alumni_info = alumni_records.iloc[0].to_dict()
    else:
        # Create default profile for new users (students)
        alumni_info = {
            'Alumni_ID': alumni_id,
            'Alumni_Name': 'New User',
            'Year_of_Joining': datetime.now().year,
            'Year_of_Passing': 'Current',
            'Alumni_Major': 'Not specified',
            'Current_Location': 'Not specified',
            'Interests': 'Not specified'
        }
    
    # Get job history
    jobs = job_df[job_df['Alumni_ID'] == alumni_id].sort_values('Start_Year', ascending=False)
    
    return alumni_info, jobs

def update_alumni_profile(alumni_id, updated_data):
    """Update alumni profile in CSV - add new row if user doesn't exist"""
    alumni_df = load_alumni_data()
    existing_records = alumni_df[alumni_df['Alumni_ID'] == alumni_id]
    
    if not existing_records.empty:
        # Update existing record
        idx = existing_records.index[0]
        for key, value in updated_data.items():
            if key in alumni_df.columns:
                alumni_df.at[idx, key] = value
    else:
        # Create new record for new students/users
        new_record = {
            'Alumni_ID': alumni_id,
            'Alumni_Name': updated_data.get('Alumni_Name', 'New User'),
            'Year_of_Joining': datetime.now().year,
            'Year_of_Passing': updated_data.get('Year_of_Passing', 'Current'),
            'Alumni_Major': updated_data.get('Alumni_Major', 'Not specified'),
            'Current_Location': updated_data.get('Current_Location', 'Not specified'),
            'Interests': updated_data.get('Interests', 'Not specified')
        }
        # Append new row
        alumni_df = pd.concat([alumni_df, pd.DataFrame([new_record])], ignore_index=True)
    
    alumni_df.to_csv(ALUMNI_CSV, index=False)
    st.cache_data.clear()

def add_job_experience(alumni_id, alumni_name, job_data):
    """Add new job experience to job_history CSV"""
    job_df = load_job_history()
    
    # Get the next Job_ID
    next_job_id = job_df['Job_ID'].max() + 1 if not job_df.empty else 1
    
    # Calculate years at company
    start_year = int(job_data['Start_Year'])
    end_year = int(job_data['End_Year']) if job_data['End_Year'] != 'Present' else datetime.now().year
    years_at_company = end_year - start_year
    
    # Create period string
    period = f"{start_year} - {job_data['End_Year']}"
    
    # Create new job record
    new_job = {
        'Job_ID': next_job_id,
        'Alumni_ID': alumni_id,
        'Alumni_Name': alumni_name,
        'Company_Name': job_data['Company_Name'],
        'Job_Title': job_data['Job_Title'],
        'Job_Location': job_data['Job_Location'],
        'Start_Year': start_year,
        'End_Year': end_year if job_data['End_Year'] != 'Present' else datetime.now().year,
        'Period': period,
        'Years_at_Company': f"{years_at_company} years" if years_at_company != 1 else "1 year"
    }
    
    # Append new job to dataframe
    job_df = pd.concat([job_df, pd.DataFrame([new_job])], ignore_index=True)
    
    # Save to CSV
    job_df.to_csv(JOB_HISTORY_CSV, index=False)
    st.cache_data.clear()

# Authentication Pages
def show_auth_page():
    """Show authentication page (login/signup)"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div style='text-align: center; margin-bottom: 2rem;'>", unsafe_allow_html=True)
        st.markdown("# 🎓")
        st.markdown("<div class='main-header'>Alumni Network Portal</div>", unsafe_allow_html=True)
        st.markdown("<div class='sub-header'>Connect with your alumni community</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["Sign In", "Sign Up"])
        
        with tab1:
            st.markdown("### Sign In")
            email = st.text_input("Email", key="login_email", placeholder="you@example.com")
            password = st.text_input("Password", type="password", key="login_password")
            
            if st.button("Sign In", use_container_width=True, type="primary"):
                if email and password:
                    success, user_data = authenticate(email, password)
                    if success:
                        st.session_state.authenticated = True
                        st.session_state.user_email = email
                        st.session_state.alumni_id = user_data['alumni_id']
                        st.session_state.user_name = user_data['full_name']
                        st.rerun()
                    else:
                        st.error("Invalid email or password")
                else:
                    st.error("Please fill in all fields")
        
        with tab2:
            st.markdown("### Sign Up")
            st.caption("Open for both students and alumni")
            
            # User type selection
            user_type = st.radio(
                "I am a:",
                ["🎓 Student", "👨‍🎓 Alumni"],
                horizontal=True,
                key="user_type"
            )
            
            full_name = st.text_input("Full Name", key="signup_name", placeholder="John Doe")
            email = st.text_input("Email", key="signup_email", placeholder="you@example.com")
            
            # Alumni ID field - optional for students, required for alumni
            if "Alumni" in user_type:
                alumni_id = st.text_input(
                    "Alumni ID", 
                    key="signup_alumni_id", 
                    placeholder="SLU202000001",
                    help="Enter your Alumni ID from the database"
                )
            else:
                alumni_id = st.text_input(
                    "Student ID (Optional)", 
                    key="signup_alumni_id", 
                    placeholder="Leave empty to auto-generate",
                    help="Optional: Enter your student ID or leave blank"
                )
            
            password = st.text_input("Password", type="password", key="signup_password")
            
            if st.button("Create Account", use_container_width=True, type="primary"):
                if full_name and email and password:
                    success, message = register_user(full_name, email, alumni_id, password, user_type)
                    if success:
                        st.success(message + " Please sign in.")
                    else:
                        st.error(message)
                else:
                    st.error("Please fill in Full Name, Email, and Password")

# Analytics Tab
def show_analytics_tab():
    """Show enhanced analytics dashboard"""
    alumni_df = load_alumni_data()
    job_df = load_job_history()
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Alumni", len(alumni_df), delta=None)
    
    with col2:
        unique_departments = alumni_df['Alumni_Major'].nunique()
        st.metric("Departments", unique_departments)
    
    with col3:
        unique_companies = job_df['Company_Name'].nunique()
        st.metric("Companies", unique_companies)
    
    with col4:
        unique_locations = alumni_df['Current_Location'].nunique()
        st.metric("Locations", unique_locations)
    
    st.markdown("---")
    
    # First row: Graduates and Department
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Graduates by Year")
        st.caption("Graduation trends over the years")
        
        graduates_by_year = alumni_df['Year_of_Passing'].value_counts().sort_index()
        fig = px.line(
            x=graduates_by_year.index,
            y=graduates_by_year.values,
            labels={'x': 'Year', 'y': 'Number of Graduates'},
            markers=True
        )
        fig.update_traces(line_color='#1e40af', marker=dict(size=8))
        fig.update_layout(
            showlegend=False,
            height=350,
            xaxis_title="",
            yaxis_title="",
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 🎓 Alumni by Department")
        st.caption("Distribution across departments")
        
        dept_counts = alumni_df['Alumni_Major'].value_counts().head(8)
        fig = px.pie(
            values=dept_counts.values,
            names=dept_counts.index,
            color_discrete_sequence=px.colors.qualitative.Set3,
            hole=0.4
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(height=350, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Second row: Top Companies and Job Locations
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏢 Top Companies")
        st.caption("Most popular employers among alumni")
        
        company_counts = job_df['Company_Name'].value_counts().head(10)
        fig = px.bar(
            y=company_counts.index,
            x=company_counts.values,
            orientation='h',
            labels={'x': 'Alumni Count', 'y': ''},
            color=company_counts.values,
            color_continuous_scale='Blues'
        )
        fig.update_layout(
            showlegend=False,
            height=400,
            xaxis_title="",
            yaxis_title="",
            coloraxis_showscale=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📍 Top Locations")
        st.caption("Cities with most alumni")
        
        location_counts = alumni_df['Current_Location'].value_counts().head(10)
        fig = px.bar(
            y=location_counts.index,
            x=location_counts.values,
            orientation='h',
            labels={'x': 'Alumni Count', 'y': ''},
            color=location_counts.values,
            color_continuous_scale='Teal'
        )
        fig.update_layout(
            showlegend=False,
            height=400,
            xaxis_title="",
            yaxis_title="",
            coloraxis_showscale=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Third row: Career Progression and Industry Distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💼 Job Titles Distribution")
        st.caption("Most common roles among alumni")
        
        job_title_counts = job_df['Job_Title'].value_counts().head(12)
        fig = px.bar(
            x=job_title_counts.values,
            y=job_title_counts.index,
            orientation='h',
            labels={'x': 'Count', 'y': ''},
            color_discrete_sequence=['#8b5cf6']
        )
        fig.update_layout(
            showlegend=False,
            height=400,
            xaxis_title="",
            yaxis_title=""
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Alumni Growth Over Time")
        st.caption("Cumulative alumni count")
        
        graduates_by_year = alumni_df['Year_of_Passing'].value_counts().sort_index()
        cumulative = graduates_by_year.cumsum()
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=cumulative.index,
            y=cumulative.values,
            mode='lines',
            fill='tozeroy',
            line=dict(color='#10b981', width=3),
            fillcolor='rgba(16, 185, 129, 0.2)'
        ))
        fig.update_layout(
            showlegend=False,
            height=400,
            xaxis_title="Year",
            yaxis_title="Total Alumni",
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Fourth row: Career Duration and Alumni by Interest
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ⏱️ Average Years at Company")
        st.caption("Job tenure distribution")
        
        # Extract years from job_df
        job_df_copy = job_df.copy()
        job_df_copy['Years'] = job_df_copy['Years_at_Company'].str.extract('(\d+)').astype(float)
        avg_years = job_df_copy.groupby('Company_Name')['Years'].mean().sort_values(ascending=False).head(10)
        
        fig = px.bar(
            x=avg_years.values,
            y=avg_years.index,
            orientation='h',
            labels={'x': 'Average Years', 'y': ''},
            color=avg_years.values,
            color_continuous_scale='YlOrRd'
        )
        fig.update_layout(
            showlegend=False,
            height=400,
            xaxis_title="",
            yaxis_title="",
            coloraxis_showscale=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Alumni Interests")
        st.caption("Top interests and skills")
        
        # Parse interests (assuming comma-separated)
        all_interests = []
        for interests in alumni_df['Interests'].dropna():
            if isinstance(interests, str):
                all_interests.extend([i.strip() for i in interests.split(',')])
        
        if all_interests:
            interests_df = pd.Series(all_interests).value_counts().head(10)
            fig = px.bar(
                x=interests_df.values,
                y=interests_df.index,
                orientation='h',
                labels={'x': 'Count', 'y': ''},
                color_discrete_sequence=['#f59e0b']
            )
            fig.update_layout(
                showlegend=False,
                height=400,
                xaxis_title="",
                yaxis_title=""
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No interest data available")

# Alumni Directory Tab
def show_directory_tab():
    """Show alumni directory with search and filters"""
    alumni_df = load_alumni_data()
    job_df = load_job_history()
    
    st.markdown("### Search & Filter Alumni")
    st.caption("Find alumni by name, graduation year, department, or company")
    
    # Filters
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        search_query = st.text_input("🔍 Search", placeholder="Name, email, or role...")
    
    with col2:
        years = ['All Years'] + sorted(alumni_df['Year_of_Passing'].unique().tolist())
        selected_year = st.selectbox("Graduation Year", years)
    
    with col3:
        departments = ['All Departments'] + sorted(alumni_df['Alumni_Major'].unique().tolist())
        selected_dept = st.selectbox("Department", departments)
    
    with col4:
        # Get current companies (latest job)
        latest_jobs = job_df.sort_values('End_Year', ascending=False).groupby('Alumni_ID').first()
        companies = ['All Companies'] + sorted(latest_jobs['Company_Name'].unique().tolist())
        selected_company = st.selectbox("Current Company", companies)
    
    # Apply filters
    filtered_df = alumni_df.copy()
    
    if search_query:
        filtered_df = filtered_df[
            filtered_df['Alumni_Name'].str.contains(search_query, case=False, na=False) |
            filtered_df['Alumni_Major'].str.contains(search_query, case=False, na=False)
        ]
    
    if selected_year != 'All Years':
        filtered_df = filtered_df[filtered_df['Year_of_Passing'] == selected_year]
    
    if selected_dept != 'All Departments':
        filtered_df = filtered_df[filtered_df['Alumni_Major'] == selected_dept]
    
    if selected_company != 'All Companies':
        alumni_with_company = latest_jobs[latest_jobs['Company_Name'] == selected_company].index
        filtered_df = filtered_df[filtered_df['Alumni_ID'].isin(alumni_with_company)]
    
    # Show results
    col1, col2 = st.columns([2, 1])
    with col1:
        st.write(f"Showing {len(filtered_df)} of {len(alumni_df)} alumni")
    with col2:
        if st.button("Clear Filters"):
            st.rerun()
    
    st.markdown("---")
    
    # Display alumni cards
    for idx, alumni in filtered_df.head(20).iterrows():
        # Get latest job
        alumni_jobs = job_df[job_df['Alumni_ID'] == alumni['Alumni_ID']].sort_values('End_Year', ascending=False)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"### {alumni['Alumni_Name']}")
            
            if not alumni_jobs.empty:
                latest_job = alumni_jobs.iloc[0]
                st.markdown(f"**{latest_job['Job_Title']}** at **{latest_job['Company_Name']}**")
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.caption(f"🎓 Class of {alumni['Year_of_Passing']}")
            with col_b:
                st.caption(f"📚 {alumni['Alumni_Major']}")
            with col_c:
                st.caption(f"📍 {alumni['Current_Location']}")
            
            if not alumni_jobs.empty:
                st.caption(f"💼 {len(alumni_jobs)} positions")
        
        with col2:
            if st.button("View Profile", key=f"view_{alumni['Alumni_ID']}"):
                st.session_state.view_alumni_id = alumni['Alumni_ID']
                st.session_state.show_alumni_profile = True
        
        st.markdown("---")
    
    # Show alumni profile modal
    if st.session_state.get('show_alumni_profile'):
        show_alumni_profile_modal(st.session_state.view_alumni_id)

def show_alumni_profile_modal(alumni_id):
    """Show detailed alumni profile in a modal-like view"""
    alumni_info, jobs = get_alumni_profile(alumni_id)
    
    with st.expander("👤 Alumni Profile", expanded=True):
        st.markdown(f"## {alumni_info['Alumni_Name']}")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"**Alumni ID:** {alumni_info['Alumni_ID']}")
        with col2:
            st.markdown(f"**Graduation:** {alumni_info['Year_of_Passing']}")
        with col3:
            st.markdown(f"**Major:** {alumni_info['Alumni_Major']}")
        
        st.markdown(f"**📍 Current Location:** {alumni_info['Current_Location']}")
        st.markdown(f"**🎯 Interests:** {alumni_info['Interests']}")
        
        st.markdown("### Work Experience")
        for idx, job in jobs.iterrows():
            st.markdown(f"**{job['Job_Title']}** at **{job['Company_Name']}**")
            st.caption(f"{job['Period']} • {job['Job_Location']} • {job['Years_at_Company']}")
            st.markdown("")
        
        if st.button("Close", key="close_profile"):
            st.session_state.show_alumni_profile = False
            st.rerun()

# My Profile Tab
def show_profile_tab():
    """Show user's profile with edit capabilities"""
    alumni_id = st.session_state.alumni_id
    alumni_info, jobs = get_alumni_profile(alumni_id)
    
    # Use the name from session if profile is not set up yet
    if alumni_info['Alumni_Name'] == 'New User':
        alumni_info['Alumni_Name'] = st.session_state.user_name
    
    # Profile header
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"# {alumni_info['Alumni_Name']}")
        if not jobs.empty:
            latest_job = jobs.iloc[0]
            st.markdown(f"### {latest_job['Job_Title']} at {latest_job['Company_Name']}")
        else:
            # Show user type for new users
            users = load_users()
            user_type = users[st.session_state.user_email].get('user_type', 'Student')
            st.markdown(f"### {user_type}")
        
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            year_display = alumni_info['Year_of_Passing'] if alumni_info['Year_of_Passing'] != 'Current' else 'Current Student'
            st.markdown(f"🎓 **{year_display}**")
        with col_b:
            st.markdown(f"📚 **{alumni_info['Alumni_Major']}**")
        with col_c:
            st.markdown(f"📍 **{alumni_info['Current_Location']}**")
    
    with col2:
        edit_mode = st.toggle("Edit Profile", value=False)
    
    st.markdown("---")
    
    # Personal Information Section
    st.markdown("## Personal Information")
    st.caption("Update your personal details and contact information")
    
    if edit_mode:
        col1, col2 = st.columns(2)
        
        with col1:
            new_name = st.text_input("Full Name", value=alumni_info['Alumni_Name'])
            new_location = st.text_input("Location", value=alumni_info['Current_Location'])
            new_major = st.text_input("Department/Major", value=alumni_info['Alumni_Major'])
        
        with col2:
            new_interests = st.text_area("Interests", value=alumni_info['Interests'], height=100)
            new_year = st.text_input("Graduation Year", value=str(alumni_info['Year_of_Passing']))
        
        if st.button("Save Changes", type="primary"):
            # Also update user's name in users.json
            users = load_users()
            users[st.session_state.user_email]['full_name'] = new_name
            save_users(users)
            st.session_state.user_name = new_name
            
            # Update alumni profile
            update_alumni_profile(alumni_id, {
                'Alumni_Name': new_name,
                'Current_Location': new_location,
                'Interests': new_interests,
                'Alumni_Major': new_major,
                'Year_of_Passing': new_year
            })
            st.success("Profile updated successfully!")
            st.rerun()
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            st.text_input("Full Name", value=alumni_info['Alumni_Name'], disabled=True)
            st.text_input("Location", value=alumni_info['Current_Location'], disabled=True)
            st.text_input("Alumni ID", value=alumni_info['Alumni_ID'], disabled=True)
        
        with col2:
            users = load_users()
            user_email = st.session_state.user_email
            st.text_input("Email", value=user_email, disabled=True)
            user_type = users[user_email].get('user_type', 'Student')
            st.text_input("Account Type", value=user_type, disabled=True)
    
    st.markdown("---")
    
    # Education Section
    st.markdown("## Education")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.text_input("Department/Major", value=alumni_info['Alumni_Major'], disabled=not edit_mode, key="dept_display")
    with col2:
        st.text_input("Degree", value="Bachelor of Science", disabled=True)
    with col3:
        st.text_input("Year", value=str(alumni_info['Year_of_Passing']), disabled=not edit_mode, key="year_display")
    
    st.markdown("---")
    
    # Work Experience Section
    users = load_users()
    user_type = users[st.session_state.user_email].get('user_type', 'Student')
    is_alumni = "Alumni" in user_type
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("## Work Experience")
        if is_alumni:
            st.caption("Your professional experience and career history")
        else:
            st.caption("Students cannot add work experience yet")
    
    with col2:
        if is_alumni:
            if st.button("➕ Add Experience", type="secondary"):
                st.session_state.show_add_experience = True
    
    # Show Add Experience Form for Alumni
    if is_alumni and st.session_state.get('show_add_experience', False):
        with st.expander("➕ Add New Work Experience", expanded=True):
            st.markdown("### Add New Position")
            
            col1, col2 = st.columns(2)
            
            with col1:
                job_title = st.text_input("Job Title*", placeholder="e.g., Senior Software Engineer", key="new_job_title")
                company_name = st.text_input("Company Name*", placeholder="e.g., Google", key="new_company_name")
                job_location = st.text_input("Location*", placeholder="e.g., San Francisco, CA", key="new_job_location")
            
            with col2:
                current_year = datetime.now().year
                start_year = st.selectbox(
                    "Start Year*", 
                    options=list(range(current_year, 1980, -1)),
                    key="new_start_year"
                )
                
                # End year can be "Present" or a year
                is_current = st.checkbox("I currently work here", key="is_current_job")
                
                if is_current:
                    end_year = "Present"
                else:
                    end_year = st.selectbox(
                        "End Year*",
                        options=list(range(current_year, 1980, -1)),
                        key="new_end_year"
                    )
            
            col1, col2, col3 = st.columns([1, 1, 2])
            
            with col1:
                if st.button("💾 Save Experience", type="primary", use_container_width=True):
                    if job_title and company_name and job_location:
                        # Validate years
                        if not is_current and int(end_year) < int(start_year):
                            st.error("End year must be after start year!")
                        else:
                            job_data = {
                                'Job_Title': job_title,
                                'Company_Name': company_name,
                                'Job_Location': job_location,
                                'Start_Year': str(start_year),
                                'End_Year': str(end_year)
                            }
                            add_job_experience(alumni_id, alumni_info['Alumni_Name'], job_data)
                            st.success("Work experience added successfully!")
                            st.session_state.show_add_experience = False
                            st.rerun()
                    else:
                        st.error("Please fill in all required fields (marked with *)")
            
            with col2:
                if st.button("❌ Cancel", use_container_width=True):
                    st.session_state.show_add_experience = False
                    st.rerun()
    
    # Display existing work experience
    if not jobs.empty:
        st.markdown("")
        for idx, job in jobs.iterrows():
            with st.container():
                col1, col2 = st.columns([4, 1])
                
                with col1:
                    st.markdown(f"### {job['Job_Title']}")
                    st.markdown(f"**{job['Company_Name']}**")
                    st.caption(f"{job['Period']} • {job['Job_Location']}")
                
                st.markdown("")
    else:
        if is_alumni:
            st.info("👆 Click 'Add Experience' to add your first work experience")
        else:
            st.info("Work experience will be available once you graduate and become an alumni")

# Events Tab
def show_events_tab():
    """Show events listing for both students and alumni"""
    st.markdown("### 🎉 Upcoming Events")
    st.caption("Discover and register for alumni events, workshops, and networking opportunities")
    
    # Get events
    events = get_static_events()
    
    # Filters
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        search_query = st.text_input("🔍 Search events", placeholder="Search by title or description...")
    
    with col2:
        event_types = ['All Types'] + sorted(list(set([e['type'] for e in events])))
        selected_type = st.selectbox("Event Type", event_types)
    
    with col3:
        sort_by = st.selectbox("Sort By", ["Date (Nearest)", "Date (Latest)", "Title", "Capacity"])
    
    # Filter events
    filtered_events = events.copy()
    
    if search_query:
        filtered_events = [e for e in filtered_events if 
                          search_query.lower() in e['title'].lower() or 
                          search_query.lower() in e['description'].lower()]
    
    if selected_type != 'All Types':
        filtered_events = [e for e in filtered_events if e['type'] == selected_type]
    
    # Sort events
    if sort_by == "Date (Nearest)":
        filtered_events = sorted(filtered_events, key=lambda x: x['date'])
    elif sort_by == "Date (Latest)":
        filtered_events = sorted(filtered_events, key=lambda x: x['date'], reverse=True)
    elif sort_by == "Title":
        filtered_events = sorted(filtered_events, key=lambda x: x['title'])
    elif sort_by == "Capacity":
        filtered_events = sorted(filtered_events, key=lambda x: x['capacity'], reverse=True)
    
    # Stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Events", len(events))
    with col2:
        total_registered = sum([e['registered'] for e in events])
        st.metric("Total Registrations", total_registered)
    with col3:
        st.metric("Event Types", len(set([e['type'] for e in events])))
    with col4:
        avg_capacity = sum([e['capacity'] for e in events]) // len(events)
        st.metric("Avg Capacity", avg_capacity)
    
    st.markdown("---")
    
    # Display events
    if not filtered_events:
        st.info("No events found matching your criteria.")
    else:
        st.write(f"Showing **{len(filtered_events)}** events")
        st.markdown("")
        
        for event in filtered_events:
            # Calculate availability
            spots_left = event['capacity'] - event['registered']
            availability_pct = (event['registered'] / event['capacity']) * 100
            
            # Color coding for availability
            if availability_pct >= 90:
                status_color = "🔴"
                status_text = "Almost Full"
            elif availability_pct >= 70:
                status_color = "🟡"
                status_text = "Filling Fast"
            else:
                status_color = "🟢"
                status_text = "Available"
            
            # Event card
            with st.container():
                col1, col2 = st.columns([1, 4])
                
                with col1:
                    st.markdown(f"<div style='font-size: 4rem; text-align: center;'>{event['image']}</div>", 
                              unsafe_allow_html=True)
                
                with col2:
                    # Title and type badge
                    st.markdown(f"### {event['title']}")
                    
                    col_a, col_b, col_c = st.columns([2, 2, 1])
                    with col_a:
                        st.markdown(f"**📅 {event['date']}** • {event['time']}")
                    with col_b:
                        st.markdown(f"**📍 {event['location']}**")
                    with col_c:
                        st.markdown(f"`{event['type']}`")
                    
                    st.markdown(f"{event['description']}")
                    
                    # Event details row
                    col_a, col_b, col_c, col_d = st.columns([2, 2, 2, 2])
                    
                    with col_a:
                        st.caption(f"👥 **Registered:** {event['registered']}/{event['capacity']}")
                    
                    with col_b:
                        st.caption(f"🪑 **Spots Left:** {spots_left}")
                    
                    with col_c:
                        st.caption(f"{status_color} **Status:** {status_text}")
                    
                    with col_d:
                        st.caption(f"👤 **By:** {event['organizer']}")
                    
                    # Progress bar for registration
                    st.progress(availability_pct / 100)
                    
                    # Register button
                    col_btn1, col_btn2, col_spacer = st.columns([1, 1, 4])
                    with col_btn1:
                        if st.button("📝 Register", key=f"register_{event['id']}", type="primary"):
                            st.success(f"✅ Successfully registered for: {event['title']}")
                            st.balloons()
                    with col_btn2:
                        if st.button("ℹ️ Details", key=f"details_{event['id']}"):
                            st.session_state[f"show_event_{event['id']}"] = True
                
                # Show detailed view if requested
                if st.session_state.get(f"show_event_{event['id']}", False):
                    with st.expander("📋 Event Details", expanded=True):
                        st.markdown(f"## {event['title']}")
                        st.markdown(f"**Type:** {event['type']}")
                        st.markdown(f"**Date:** {event['date']}")
                        st.markdown(f"**Time:** {event['time']}")
                        st.markdown(f"**Location:** {event['location']}")
                        st.markdown(f"**Organizer:** {event['organizer']}")
                        st.markdown("---")
                        st.markdown(f"**Description:**")
                        st.markdown(f"{event['description']}")
                        st.markdown("---")
                        st.markdown(f"**Capacity:** {event['capacity']} attendees")
                        st.markdown(f"**Registered:** {event['registered']} people")
                        st.markdown(f"**Available Spots:** {spots_left}")
                        
                        if st.button("Close", key=f"close_{event['id']}"):
                            st.session_state[f"show_event_{event['id']}"] = False
                            st.rerun()
                
                st.markdown("---")

# Main Dashboard
def show_dashboard():
    """Show main dashboard with tabs"""
    # Header
    col1, col2 = st.columns([6, 1])
    
    with col1:
        st.markdown("# 🎓 Alumni Dashboard")
        st.markdown(f"Welcome back, **{st.session_state.user_name}**!")
    
    with col2:
        if st.button("🚪 Logout"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Analytics", "👥 Alumni Directory", "🎉 Events", "👤 My Profile"])
    
    with tab1:
        show_analytics_tab()
    
    with tab2:
        show_directory_tab()
    
    with tab3:
        show_events_tab()
    
    with tab4:
        show_profile_tab()

# Main App
def main():
    """Main application entry point"""
    # Initialize session state
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    
    # Show appropriate page
    if st.session_state.authenticated:
        show_dashboard()
    else:
        show_auth_page()

if __name__ == "__main__":
    main()

