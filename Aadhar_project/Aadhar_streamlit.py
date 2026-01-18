# app.py
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# Import our custom modules
import logic      
import database   

# Page Config
st.set_page_config(page_title="Aadhar Project", layout="centered")

def main():
    st.title("Aadhar Number Verification ")
    
    # 1. Initializing the  Database
    database.init_db()

    # 2. Create Tabs
    tab1, tab2 = st.tabs(["Verification Form", "Database History"])

    # --- TAB 1: INPUT FORM (Auto-Reset Feature) ---
    with tab1:
        st.subheader("Verify a New Number")
        
        # we are using 'st.form' beacause after submitting it will reset automatically
        with st.form("aadhar_form", clear_on_submit=True):
            user_input = st.text_input("Enter 12-digit Aadhar Number:", max_chars=12)
            
            # Submit button
            submitted = st.form_submit_button("Verify & Save")
            
            if submitted:
                # Step A: Verify
                is_valid, message = logic.verify_aadhar_number(user_input)
                
                # Step B: Status
                status = "Valid" if is_valid else "Invalid"
                
                # Step C: Save to DB
                database.insert_record(user_input, status, message)
                
                # Step D: Show Result
                if is_valid:
                    st.success(f"✅ Verified: {user_input} - {message}")
                else:
                    st.error(f"❌ Rejected: {user_input} - {message}")
                
                st.info("Note: Text box has been reset for the next entry.")

    # --- TAB 2: DATABASE VIEW (Date Filter Feature) ---
    with tab2:
        st.subheader("Stored Records")
        
        # Step E: Get data
        df = database.fetch_all_records()
        
        if not df.empty:
            # --- DATE FILTER LOGIC ---
            
            # 1. Convert timestamp string to datetime object for calculation
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            
            # 2. Create Filter Options
            filter_option = st.selectbox(
    "Filter by Time:",
    ["All Time", "Today", "Last 7 Days", "Last 30 Days", "Last 365 Days"]
)

        # Apply Filter
            if filter_option == "Today":
                today_date = datetime.now().date()
                df = df[df['timestamp'].dt.date == today_date]

            elif filter_option == "Last 7 Days":
                cutoff_date = datetime.now() - timedelta(days=7)
                df = df[df['timestamp'] >= cutoff_date]

            elif filter_option == "Last 30 Days":
                cutoff_date = datetime.now() - timedelta(days=30)
                df = df[df['timestamp'] >= cutoff_date]

            elif filter_option == "Last 365 Days":
                cutoff_date = datetime.now() - timedelta(days=365)
                df = df[df['timestamp'] >= cutoff_date]


            # --- DISPLAY DATA ---
            st.write(f"Showing records for: **{filter_option}**")
            
            # Highlight Logic
            def color_status(val):
                color = '#d4edda' if val == 'Valid' else '#f8d7da'
                return f'background-color: {color}; color: black'

            st.dataframe(df.style.applymap(color_status, subset=['status']), use_container_width=True)
            
            st.write(f"Total Records found: {len(df)}")
            
        else:
            st.info("No data available yet.")

if __name__ == "__main__":
    main()