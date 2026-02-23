## 🔐 File Integrity Monitoring (FIM) System

A Python-based File Integrity Monitoring (FIM) system developed as part of my cybersecurity learning journey.

This project monitors files inside a selected folder and detects unauthorized changes using SHA-256 hashing.

---

## 📌 Project Objective

The goal of this project is to understand how file integrity works in cybersecurity and how systems detect file tampering.

File Integrity Monitoring helps in:
- Detecting unauthorized file modifications
- Identifying deleted files
- Detecting newly added files
- Maintaining system security

---

## ⚙️ How It Works

1. The program scans all files inside a selected folder.
2. It generates SHA-256 hash values for each file.
3. These hash values are stored inside a `baseline.json` file.
4. During integrity check:
   - If a file hash changes → File Modified
   - If a file is missing → File Deleted
   - If a new file appears → New File Added

The system compares the current file state with the stored baseline to detect changes.

---

## 🛠 Technologies Used

- Python
- os module
- hashlib (SHA-256 hashing)
- json module
- VS Code

---

## ✨ Features

- Folder scanning using os.walk()
- Secure SHA-256 hash generation
- Baseline snapshot creation
- Detection of modified, deleted, and new files
- Simple menu-driven interface

---

## 🚀 How to Run the Project

1. Make sure Python is installed.
2. Clone this repository.
3. Create a folder named `monitor_folder`.
4. Place some test files inside it.
5. Run the program:
6. 
6. First create the baseline.
7. Modify/add/delete files and run integrity check.

---

## 📚 What I Learned

- How cryptographic hashing works
- How file integrity is verified
- How cybersecurity systems detect tampering
- How to structure and build a Python security project

---

## 🔮 Future Improvements

- Real-time monitoring
- Logging system
- Email alerts
- Web-based dashboard
- GUI version

---

## 👨‍💻 Author

Shantanu Rathod
B.Tech CSE (Cybersecurity & Digital Forensics)  
VIT Bhopal
