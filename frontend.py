import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import random
from backend import DiskScheduler # Import your backend module

# --- Page Config ---
st.set_page_config(page_title="AI Disk Scheduler", layout="wide")

st.title("🤖 AI-Based Disk Scheduling System")
st.markdown("""
This project compares traditional OS algorithms (**FCFS, SSTF, SCAN**) 
against an **Intelligent AI Agent** that balances seek time and starvation.
""")

# --- Sidebar: Input Controls ---
st.sidebar.header("Simulation Settings")
DISK_SIZE = st.sidebar.slider("Disk Size (Cylinders)", 100, 500, 200)
START_HEAD = st.sidebar.number_input("Initial Head Position", 0, DISK_SIZE-1, 50)
NUM_REQUESTS = st.sidebar.slider("Number of Requests", 5, 50, 20)

# Button to generate new random requests
if st.sidebar.button("Generate Random Requests"):
    st.session_state['requests'] = [random.randint(0, DISK_SIZE-1) for _ in range(NUM_REQUESTS)]

# Ensure requests exist in session state
if 'requests' not in st.session_state:
    st.session_state['requests'] = [random.randint(0, DISK_SIZE-1) for _ in range(NUM_REQUESTS)]

requests = st.session_state['requests']
st.write(f"**Current Request Queue:** {requests}")

# --- Execution ---
if st.button("Run Simulation"):
    # Initialize Backend
    scheduler = DiskScheduler(START_HEAD, requests, DISK_SIZE)
    
    # Run all algorithms
    seq_fcfs, thm_fcfs = scheduler.run_fcfs()
    seq_sstf, thm_sstf = scheduler.run_sstf()
    seq_scan, thm_scan = scheduler.run_scan()
    seq_ai, thm_ai = scheduler.run_ai_agent()
    
    # --- Results Display ---
    
    # 1. Metrics Table
    st.subheader("1. Performance Metrics (Total Head Movement)")
    results_data = {
        "Algorithm": ["FCFS", "SSTF", "SCAN", "AI-Agent"],
        "Total Head Movement": [thm_fcfs, thm_sstf, thm_scan, thm_ai],
        "Efficiency": ["Baseline", "High", "High", "Optimized"]
    }
    df = pd.DataFrame(results_data)
    st.table(df)
    
    # 2. Bar Chart Comparison
    st.subheader("2. Comparative Analysis")
    fig, ax = plt.subplots(figsize=(10, 5))
    colors = ['#bdc3c7', '#f39c12', '#2980b9', '#2ecc71'] # Grey, Orange, Blue, Green
    bars = ax.bar(df["Algorithm"], df["Total Head Movement"], color=colors)
    
    # Add numbers on top of bars
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, yval + 5, int(yval), ha='center', va='bottom')
        
    ax.set_ylabel("Total Cylinders Traversed")
    ax.set_title("Lower is Better")
    st.pyplot(fig)
    
    # 3. Trajectory Visualization
    st.subheader("3. Head Movement Trajectory")
    
    # Let user choose which algos to compare
    options = st.multiselect(
        "Select Algorithms to Compare",
        ["FCFS", "SSTF", "SCAN", "AI-Agent"],
        ["SSTF", "AI-Agent"] # Defaults
    )
    
    if options:
        fig2, ax2 = plt.subplots(figsize=(12, 6))
        
        if "FCFS" in options:
            ax2.plot(seq_fcfs, label='FCFS', linestyle='--', alpha=0.5)
        if "SSTF" in options:
            ax2.plot(seq_sstf, label='SSTF', marker='o', alpha=0.7)
        if "SCAN" in options:
            ax2.plot(seq_scan, label='SCAN', marker='x', alpha=0.7)
        if "AI-Agent" in options:
            ax2.plot(seq_ai, label='AI-Agent', linewidth=3, color='green')
            
        ax2.set_xlabel("Step Number")
        ax2.set_ylabel("Cylinder Number")
        ax2.legend()
        ax2.grid(True)
        st.pyplot(fig2)
