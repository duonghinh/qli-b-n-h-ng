#!/usr/bin/env python3
"""
Script để chạy Integration Tests và System Tests đơn giản
Theo báo cáo kiểm thử phần mềm
"""

import pytest
import os
import re

def run_and_format_tests():
    print("INTEGRATION & SYSTEM TESTING")
    print("==================================================")
    
    # Run pytest for integration and system tests
    result = pytest.main([
        'test_integration_simple.py', 
        'test_system_simple.py',
        '-v', 
        '--tb=no', 
        '--disable-warnings', 
        '--color=no'
    ])
    
    # Read the raw output from .pytest_results.txt
    output_file = ".pytest_results.txt"
    if os.path.exists(output_file):
        with open(output_file, 'r', encoding='utf-8') as f:
            raw_output = f.read()
        os.remove(output_file)  # Clean up the temporary file
    else:
        print("Error: Pytest output file not found.")
        return
    
    # Process output to match the image format
    lines = raw_output.split('\n')
    test_results = []
    total_tests = 0
    passed_count = 0
    
    for line in lines:
        # Regex to find lines like 'test_file.py::TestClass::test_method PASSED'
        match = re.match(r'^(.*?)(::.*?)( PASSED| FAILED| SKIPPED| ERROR| XFAIL| XPASS)$', line)
        if match:
            full_path = match.group(1)
            test_id = match.group(2)
            status = match.group(3).strip()
            
            # Extract just the filename from the full path
            filename = os.path.basename(full_path)
            
            # Reconstruct the test name as seen in the image
            formatted_test_name = f"{filename}{test_id}"
            
            test_results.append((formatted_test_name, status))
            total_tests += 1
            if status == "PASSED":
                passed_count += 1
    
    # Print formatted results with percentages
    if total_tests > 0:
        if passed_count == total_tests:
            print("✔ PASSED\n")
        else:
            print("✗ SOME FAILED\n")
            
        for i, (test_name, status) in enumerate(test_results):
            percentage = int(((i + 1) / total_tests) * 100)
            print(f"{test_name} {status} [{percentage}%]")
    else:
        print("No tests found or run.")
    
    # Print summary line
    summary_match = re.search(r'=(\s*\d+\s*(?:passed|failed|skipped|error|xfailed|xpassed),?\s*)+ in ([\d.]+s) =', raw_output)
    if summary_match:
        summary_text = summary_match.group(0).strip()
        print(f"\n{summary_text}")
    else:
        print("\n======= Test summary not found ========")

if __name__ == "__main__":
    # Create a temporary file to store pytest results
    with open(".pytest_results.txt", "w") as f:
        # Redirect stdout to the file
        import sys
        old_stdout = sys.stdout
        sys.stdout = f
        try:
            pytest.main([
                'test_integration_simple.py', 
                'test_system_simple.py',
                '-v', 
                '--tb=no', 
                '--disable-warnings', 
                '--color=no', 
                '--strict-markers'
            ])
        finally:
            sys.stdout = old_stdout  # Restore stdout
    
    run_and_format_tests()
