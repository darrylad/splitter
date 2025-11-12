from pathlib import Path
from typing import Dict, List
from logger import logged_input

def display_csv_info(csv_files: Dict[Path, Dict]):
    """
    Display information about all CSV files found.
    
    Args:
        csv_files: Dictionary mapping file paths to their info
    """
    print("\n" + "="*60)
    print("CSV FILES FOUND")
    print("="*60)
    
    for csv_path, info in csv_files.items():
        print(f"\nFile: {csv_path.name}")
        print(f"  Total data points: {info['total_rows']}")
        if info['first_point']:
            print(f"  First data point: {info['first_point']}")
    
    print("\n" + "="*60 + "\n")

def get_user_choice(prompt: str, valid_choices: List[str]) -> str:
    """
    Get user input with validation.
    
    Args:
        prompt: Prompt message
        valid_choices: List of valid input choices
        
    Returns:
        User's choice
    """
    while True:
        choice = logged_input(prompt).strip()
        if choice in valid_choices:
            return choice
        print(f"Invalid choice. Please enter one of: {', '.join(valid_choices)}")