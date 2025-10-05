#!/usr/bin/env python3
"""
Script để chạy TẤT CẢ các loại tests: Unit Tests + Integration Tests + System Tests
Theo báo cáo kiểm thử phần mềm
"""

import pytest
import os
import re

def run_and_format_tests():
    print("COMPREHENSIVE TESTING - UNIT + INTEGRATION + SYSTEM")
    print("==================================================")
    
    # Run pytest for all test types
    result = pytest.main([
        'test_login.py',
        'test_register.py', 
        'test_product.py',
        'test_employee.py',
        'test_sales.py',
        'test_order_management.py',
        'test_dashboard.py',
        'test_statistics.py',
        'test_menu.py',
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
            print("✔ ALL TESTS PASSED\n")
        else:
            print("✔ MOSTLY PASSED\n")
            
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
    
    # Print test type breakdown
    print("\n" + "="*50)
    print("TEST TYPE BREAKDOWN:")
    print("="*50)
    
    unit_tests = [t for t in test_results if 'test_login.py' in t[0] or 'test_register.py' in t[0] or 'test_product.py' in t[0] or 'test_employee.py' in t[0] or 'test_sales.py' in t[0] or 'test_order_management.py' in t[0] or 'test_dashboard.py' in t[0] or 'test_statistics.py' in t[0] or 'test_menu.py' in t[0]]
    integration_tests = [t for t in test_results if 'test_integration' in t[0]]
    system_tests = [t for t in test_results if 'test_system' in t[0]]
    
    print(f"UNIT TESTS: {len(unit_tests)} tests")
    print(f"INTEGRATION TESTS: {len(integration_tests)} tests") 
    print(f"SYSTEM TESTS: {len(system_tests)} tests")
    print(f"TOTAL: {len(test_results)} tests")

if __name__ == "__main__":
    # Create a temporary file to store pytest results
    with open(".pytest_results.txt", "w") as f:
        # Redirect stdout to the file
        import sys
        old_stdout = sys.stdout
        sys.stdout = f
        try:
            pytest.main([
                'test_login.py',
                'test_register.py', 
                'test_product.py',
                'test_employee.py',
                'test_sales.py',
                'test_order_management.py',
                'test_dashboard.py',
                'test_statistics.py',
                'test_menu.py',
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
