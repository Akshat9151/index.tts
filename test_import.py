import sys
import os

# Add the current directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

try:
    from audiotools import ml
    print("Successfully imported audiotools.ml")
except Exception as e:
    print(f"Error importing audiotools.ml: {e}")
    
try:
    from descript_audiotools import ml
    print("Successfully imported descript_audiotools.ml")
except Exception as e:
    print(f"Error importing descript_audiotools.ml: {e}")