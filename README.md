# AI-Based Test Case Prioritization using Selenium

## Overview
This project demonstrates how Artificial Intelligence can be integrated with Selenium automation to prioritize high-risk test cases based on historical test execution data.

## Tech Stack
- Python
- Selenium WebDriver
- Machine Learning (Logistic Regression)
- CSV Dataset

## How It Works
1. Selenium automation tests are executed
2. Test execution results are stored in a CSV file
3. Machine learning model analyzes failure history
4. High-risk test cases are identified and prioritized for regression testing

## How to Run
1. Run Selenium test:
   python test_login.py
2. Run AI model:
   python ai_model.py

## Use Case
If a test case (e.g., Login) fails multiple times in previous runs, it is marked as high-risk and executed first in future test cycles.
