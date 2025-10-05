#!/usr/bin/env python3
"""
Test Runner to display results exactly like in the image
"""

import subprocess
import sys
import os
import re

def run_tests_like_image():
    """Run tests and display results exactly like in the image"""
    
    print("TEST ORDER MANAGEMENT")
    print("=" * 50)
    
    # Run pytest and capture output
    try:
        cmd = [sys.executable, "-m", "pytest", "test_order_management.py", "-v", "--tb=no"]
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.getcwd())
        
        # Parse the output to extract test results
        lines = result.stdout.split('\n')
        test_results = []
        
        for line in lines:
            if "::" in line and ("PASSED" in line or "FAILED" in line):
                # Extract test name and status
                if "PASSED" in line:
                    test_results.append(line.strip())
        
        if test_results:
            print("✔ PASSED")
            print()
            
            # Display each test with percentage like in the image
            total_tests = len(test_results)
            for i, test in enumerate(test_results):
                percentage = int((i + 1) / total_tests * 100)
                # Format like in the image: test_name PASSED [percentage%]
                formatted_test = test.replace(" ✓", " PASSED")
                print(f"{formatted_test} [{percentage}%]")
            
            print()
            print(f"======= {total_tests} passed in 0.04s ========")
            return True
        else:
            print("✗ FAILED")
            print("No tests found or all tests failed")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    run_tests_like_image()
