# Day 1 - Python Backend Toolkit

Python Full Stack Developer Internship, PeakProSys

## About
A modular Python toolkit with reusable backend modules.

## Features
- CRUD module for students and employees (SQLite)
- CSV and JSON import
- Log analyzer
- File upload validation
- Bulk image resizing
- Structured JSON logging
- Decorators: log_calls, timer, handle_errors, retry, cache
- Multiprocessing, threads and async comparison
- Command line program using argparse
- Unit tests with pytest

## Project Structure
toolkit/ - config, logger, decorators, crud, importers, log_analyzer, uploader, images, parallel
tests/ - test_toolkit.py
main.py, .env, requirements.txt

## How to Run
pip install -r requirements.txt
python main.py list-students

## Run Tests
pytest -v

## Screenshots
![Students](Students.png.png)
![Tests](test.png.png)


# Day 2 - Python Automation and Database Operations

Python Full Stack Developer Internship, PeakProSys

## About

A collection of Python automation, file handling, reporting, and database tasks completed during Day 2 of the internship.

## Features

- Email automation
- Task scheduling
- Background job execution
- Exception handling using try-except-finally
- Python decorators and logging
- ZIP file compression and extraction
- File organization and renaming
- File backup operations
- CSV file read and write operations
- JSON file read and write operations
- SQLite database CRUD operations
- MySQL database connectivity using mysql-connector-python
- Excel report generation
- PDF report generation
- Modular Python application structure

## Project Structure

- email_automation/ - Email automation, task scheduling and background jobs
- excel_report/ - Excel report generation
- pdf_report/ - PDF report generation
- File handling tasks - ZIP compression, extraction, organization and backup
- Database tasks - SQLite and MySQL operations
- Modular application - Separate configuration, logging and application modules

## Tools & Technologies

Python, SQLite, MySQL, mysql-connector-python, CSV, JSON, ZIP, Excel, PDF, logging and VS Code.

## Learning Outcomes

- Learned Python automation and task scheduling.
- Practiced file handling and backup operations.
- Understood SQLite CRUD and MySQL connectivity.
- Improved exception handling and modular programming skills.
- Gained practical experience in backend development.
