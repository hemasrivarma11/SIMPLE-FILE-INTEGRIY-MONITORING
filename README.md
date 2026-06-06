# SIMPLE-FILE-INTEGRIY-MONITORING
File Integrity Monitoring (FIM) using SHA-256 Hashing

A simple File Integrity Monitoring (FIM) project built with Python that detects unauthorized changes to a file by comparing SHA-256 hashes before and after modification. This project demonstrates one of the fundamental concepts used in cybersecurity for integrity verification and tamper detection.

📌 Features
Generate SHA-256 hashes of files
Detect file modifications
Simple integrity monitoring
Lightweight and beginner-friendly
Uses Python's built-in hashlib module
🛠️ Technologies Used
Python 3
Hashlib (SHA-256)

📂 Project Structure
FIM/
│
├── important.txt
├── nohash.py
├── hash.py
├── README.md
└── FIM.png

🚀 Project Overview

This project contains two programs:

1️⃣ Hash Generator

Generates the SHA-256 hash value of a file.

2️⃣ File Integrity Monitor

Monitors a file and checks whether it has been modified by comparing hashes before and after changes.

🔍 How It Works
Step 1: Generate Initial Hash

The program reads the target file and calculates its SHA-256 hash.

Step 2: Monitor File

The monitor stores the original hash value and waits for the user to modify the file.

Step 3: Verify Integrity

A new hash is generated and compared with the original hash.

If hashes match → No changes detected.
If hashes differ → File modified.
💻 Installation

Clone the repository:

git clone https://github.com/yourusername/file-integrity-monitor.git
cd file-integrity-monitor
▶️ Run the Hash Generator
python nohash.py

Example Output:

SHA256 Hash:
35fbbe430125a55cc8384a12683ae1db191879215b4c5faa38a0077b880c43de
▶️ Run the File Integrity Monitor
python hash.py

Example Output:

Monitoring file...
Modify the file and press ENTER

File Modified!

or

Monitoring file...
Modify the file and press ENTER

No Changes Detected
📸 Sample Demonstration
Before Modification
SHA256 Hash:
35fbbe430125a55cc8384a12683ae1db191879215b4c5faa38a0077b880c43de
After Modification
SHA256 Hash:
20df2f565c2b820e75d8f4c1f77306405e37e094c4174ad7201717a3e60065fd
Detection Result
Monitoring file...
Modify the file and press ENTER

File Modified!
🔒 Cybersecurity Relevance

File Integrity Monitoring is widely used in:

Security Operations Centers (SOC)
Intrusion Detection Systems (IDS)
Malware Detection
Digital Forensics
Compliance Monitoring
Change Management
🎯 Learning Outcomes

Through this project, I learned:

Cryptographic hashing concepts
SHA-256 algorithm usage
File integrity verification
Cybersecurity monitoring fundamentals
Python file handling
Tamper detection mechanisms
🌟 Future Improvements
Real-time monitoring
Monitor multiple files
Directory monitoring
Email alerts
Log generation
GUI dashboard
SIEM integration
⚠️ Disclaimer

This project is intended for educational and cybersecurity learning purposes only. It demonstrates basic file integrity monitoring techniques used in security environments.

👨‍💻 Author

Hemasri Bolishetty
Cybersecurity Student | Python Enthusiast | Aspiring Penetration Tester
