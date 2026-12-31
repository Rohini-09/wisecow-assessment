

\# Problem Statement 2 – Python Automation Scripts



This folder contains two Python scripts developed as part of the AccuKnox DevOps Trainee Practical Assessment.



\## Objectives Completed



\### 1. System Health Monitoring Script



File: `system\_health\_monitor.py`



This script monitors system health by checking:



\- CPU usage

\- Memory usage

\- Disk space usage

\- Number of running processes



\*\*Alert Thresholds:\*\*

\- CPU usage: 80%

\- Memory usage: 80%

\- Disk usage: 80%



If CPU, memory, or disk usage exceeds its threshold, the script displays an alert in the console and saves it in a log file named `system\_health.log`.



\*\*Requirements:\*\*



Python 3 and psutil library.



Install dependency:



```bash

pip install psutil

```



Run the script:



```bash

python system\_health\_monitor.py

```



\### 2. Application Health Checker



File: `application\_health\_checker.py`



This script checks whether an application is available by sending an HTTP request and evaluating its HTTP status code.



\*\*Features:\*\*



\- Accepts an application URL from the user.

\- Checks application availability using HTTP requests.

\- Uses a 10-second request timeout.

\- Reports application status as UP or DOWN.

\- Displays the HTTP status code.

\- Handles connection and request errors.

\- Supports HTTPS certificate verification using a local CA certificate when available.



\*\*Requirements:\*\*



Python 3 and requests library.



Install dependency:



```bash

pip install requests

```



Run the script:



```bash

python application\_health\_checker.py

```



Enter the application URL when prompted.



\## Testing



Both scripts were executed and tested successfully.



\*\*System Health Monitoring Script:\*\*

\- Successfully displayed CPU, memory, disk usage, and running process count.

\- Generated an alert when memory usage exceeded the configured threshold.

\- Created a system health log file.



\*\*Application Health Checker:\*\*

\- Tested with the Wisecow application URL: `https://wisecow.local`

\- Application Status: UP

\- HTTP Status Code: 200

\- HTTPS certificate verification succeeded using the local CA certificate.



\## Project Structure



```text

problem-statement-2/

│

├── system\_health\_monitor.py

├── application\_health\_checker.py

└── README.md

```



\## Technologies Used



\- Python 3

\- psutil

\- requests

\- HTTP/HTTPS

\- Windows for local development and testing



Note: The System Health Monitoring script is designed to monitor Linux system metrics and can also be tested on Windows. The application health checker supports HTTP and HTTPS endpoints.
