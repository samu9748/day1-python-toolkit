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
