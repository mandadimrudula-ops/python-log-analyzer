🐍 Python Log Analyzer
📌 Project Overview

Python Log Analyzer is a command-line application developed using Python to analyze application and system log files. It helps identify errors, warnings, failed requests, and other important events from log data.

The tool simplifies log monitoring and troubleshooting by extracting useful information, filtering log entries, and generating summary reports.

🚀 Features
Log File Analysis: Read and analyze application log files.
Error Detection: Identify and display ERROR messages.
Warning Detection: Identify WARNING messages.
Log Filtering: Filter logs based on severity levels.
Keyword Search: Search log files for specific keywords.
Error Summary: Generate summaries of errors and warnings.
Report Generation: Generate reports containing log analysis results.
Exception Handling: Handle missing files and invalid log entries.

🛠️ Technologies Used
Python 3
File Handling
Regular Expressions (Regex)
Python Logging Module
Collections Module
OS and Pathlib Modules
📂 Project Structure
text
python-log-analyzer/
│
├── logs/
│   └── application.log
│
├── reports/
│   └── log-report.txt
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation

Step 1: Clone the repository

bash
git clone <your-github-repository-url>


Step 2: Navigate to the project directory

bash
cd python-log-analyzer


Step 3: Create a virtual environment

bash
python -m venv venv


Step 4: Activate the virtual environment

Windows:

bash
venv\Scripts\activate


Linux/macOS:

bash
source venv/bin/activate


Step 5: Install dependencies

bash
pip install -r requirements.txt

▶️ How to Run

Execute the following command:

bash
python main.py


The application will start analyzing the log file and display the results in the terminal.

📄 Sample Log File

Example application.log:

text
2026-12-16 10:00:01 INFO Application started
2026-12-16 10:01:15 WARNING High memory usage detected
2026-12-16 10:02:30 ERROR Database connection failed
2026-12-16 10:03:45 INFO User logged in
2026-12-16 10:04:10 ERROR Server timeout occurred

📊 Sample Output
text
========== PYTHON LOG ANALYZER ==========

Total Log Entries : 5

INFO Messages     : 2
WARNING Messages  : 1
ERROR Messages    : 2

========== ERROR SUMMARY ==========

1. Database connection failed
2. Server timeout occurred

Analysis completed successfully!

Report generated: reports/log-report.txt

 Project Objectives
 
Automate log file analysis.
Identify application errors and warnings.
Improve troubleshooting efficiency.
Understand Python file handling and data processing.
Develop practical Python scripting skills.
 Future Enhancements
Support multiple log file formats.
Add real-time log monitoring.
Generate CSV and JSON reports.
Add graphical dashboards.
Implement email notifications for critical errors.
Integrate with monitoring tools.


M.mrudula 
Aspiring DevOps Engineer

📜 License

This project is licensed under the MIT License.
