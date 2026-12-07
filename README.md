# \# Inventory Management System – Jenkins CI Automation

# 

# \## Project Description

# 

# This project is a simple Inventory Management System developed using Python and Flask.

# 

# It helps manage products by adding, viewing, updating, and deleting product details. It also checks product stock, validates prices, and generates low-stock alerts.

# 

# The main goal of this project is to learn and implement Continuous Integration (CI) using Jenkins.

# 

# Jenkins automatically fetches code from GitHub, installs required packages, runs test cases, generates test reports, and archives build files.

# 

# \## Technologies Used

# 

# \- Python

# \- Flask

# \- Pytest

# \- Git

# \- GitHub

# \- Jenkins

# \- Windows Agent

# \- MySQL (future integration)

# 

# \## Project Features

# 

# \- Add new products.

# \- View all products.

# \- Update product quantity.

# \- Delete products.

# \- Check available stock.

# \- Validate product prices.

# \- Generate low-stock alerts.

# 

# \## Project Structure

# 

# ```text

# inventory-management-system/

# │

# ├── app/

# │   ├── \_\_init\_\_.py

# │   ├── inventory.py

# │   └── config.py

# │

# ├── tests/

# │   ├── test\_inventory.py

# │   └── test\_validation.py

# │

# ├── reports/

# │

# ├── requirements.txt

# ├── run.py

# ├── Jenkinsfile

# ├── README.md

# └── .gitignore

# ```

# 

# \## How the Project Works

# 

# 1\. Developer pushes code to GitHub.

# 2\. Jenkins fetches the latest code.

# 3\. Jenkins installs Python dependencies.

# 4\. Jenkins runs automated test cases using Pytest.

# 5\. Jenkins tests the application.

# 6\. Jenkins generates test reports.

# 7\. Jenkins archives build artifacts.

# 8\. Jenkins maintains build history.

# 

# \## Jenkins Jobs

# 

# This project uses three types of Jenkins jobs:

# 

# \*\*1. Freestyle Job\*\*

# \- Connects Jenkins with GitHub.

# \- Fetches source code.

# \- Installs dependencies.

# \- Runs initial tests.

# 

# \*\*2. Pipeline Job\*\*

# \- Automates the CI process using a Jenkinsfile.

# \- Executes different build stages.

# \- Generates test reports.

# \- Archives build artifacts.

# 

# \*\*3. Matrix Job\*\*

# \- Runs tests under multiple configurations.

# \- Helps verify application functionality in different environments.

# 

# \## Installation and Setup

# 

# \### Step 1: Clone the Repository

# 

# ```bash

# git clone https://github.com/YOUR-USERNAME/inventory-management-system.git

# ```

# 

# \### Step 2: Go to the Project Folder

# 

# ```bash

# cd inventory-management-system

# ```

# 

# \### Step 3: Create Virtual Environment

# 

# ```bash

# py -m venv venv

# ```

# 

# \### Step 4: Activate Virtual Environment

# 

# ```powershell

# .\\venv\\Scripts\\Activate.ps1

# ```

# 

# \### Step 5: Install Dependencies

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### Step 6: Run the Application

# 

# ```bash

# python run.py

# ```

# 

# Application URL:

# 

# `http://127.0.0.1:5000`

# 

# \## Run Test Cases

# 

# Execute the following command:

# 

# ```bash

# python -m pytest -v

# ```

# 

# Generate test report:

# 

# ```bash

# python -m pytest tests/ -v --junitxml=reports/test-results.xml

# ```

# 

# \## Test Results

# 

# Pytest is used to test the application.

# 

# The tests check:

# 

# \- Adding products.

# \- Viewing products.

# \- Updating quantities.

# \- Deleting products.

# \- Checking stock.

# \- Validating product prices.

# \- Handling invalid inputs.

# \- Generating low-stock alerts.

# 

# \## Future Improvements

# 

# \- Integrate MySQL database.

# \- Add user login and authentication.

# \- Create a frontend for the application.

# \- Add Linux build environment.

# \- Improve automated testing.

# 

# \## Author

# 

# \*\*Shrikant Jawanar\*\*

# 

# GitHub: https://github.com/shrikantjawanar-tech/inventory-management-system.git

# \---

# 

# \*\*Project Purpose:\*\* This project is developed to gain practical knowledge of Python application development and Jenkins Continuous Integration automation.

