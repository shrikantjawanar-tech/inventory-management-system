# Inventory Management System

## About the Project

This is a simple Inventory Management System developed using Python and Flask.

It is used to manage product details and stock quantities. This project also demonstrates Continuous Integration (CI) automation using Jenkins.

## Technologies Used

- Python
- Flask
- Pytest
- Git and GitHub
- Jenkins

## Features

- Add new products.
- View all products.
- Update product quantity.
- Delete products.
- Check available stock.
- Validate product prices.
- Generate low-stock alerts.

## Project Structure

```text
inventory-management-system/
│
├── app/
│   ├── __init__.py
│   ├── inventory.py
│   └── config.py
│
├── tests/
│   ├── test_inventory.py
│   └── test_validation.py
│
├── reports/
│
├── requirements.txt
├── run.py
├── Jenkinsfile
├── README.md
└── .gitignore
```

## How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/shrikantjawanar-tech/inventory-management-system.git
```

**2. Open the project folder**

```bash
cd inventory-management-system
```

**3. Create a virtual environment**

```bash
py -m venv venv
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
python run.py
```

Application URL: `http://127.0.0.1:5000`

## Run Tests

```bash
python -m pytest -v
```

## Jenkins CI Automation

Jenkins is used to automate the following tasks:

- Fetch source code from GitHub.
- Install Python dependencies.
- Execute automated test cases.
- Run tests under multiple configurations.
- Generate test reports.
- Archive build artifacts.
- Maintain build history.

## Future Improvements

- Integrate MySQL database.
- Add user authentication.
- Improve application features.

## Author

Your Name

GitHub: https://github.com/shrikantjawanar-tech
:::