import os
import sys

# This tells Python to run the command "streamlit run frontend.py" for you
try:
    print("Starting the AI Disk Scheduler Dashboard...")
    # Using python -m streamlit ensures it finds the module
    os.system(f'"{sys.executable}" -m streamlit run frontend.py') 
except Exception as e:
    print(f"Error: {e}")
    input("Press Enter to close...")
