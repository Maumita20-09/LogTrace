# 🔍 LogTrace - Log Analyzer

LogTrace is a lightweight cybersecurity tool that analyzes log files to detect suspicious activity such as failed login attempts, repeated access from specific IPs, and system errors.

---

## 🚀 Features

* 📂 Upload and analyze `.log` files
* 🔐 Detect failed login attempts
* 🌐 Extract and track IP activity
* ❌ Count system errors
* ⚠ Identify suspicious IPs based on frequency
* 📊 Simple and clear output for quick analysis

---

## 🧠 Use Case

* Intrusion detection (basic)
* Log monitoring and analysis
* Brute-force attack identification
* Learning SIEM fundamentals
* Cybersecurity mini-project for students

---

## 🗂️ Project Structure

```
LogTrace/
│
├── app.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/Maumita20-09/LogTrace.git
cd LogTrace
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
python app.py
```

---

## 🌐 Usage

1. Open the app in your browser (`http://localhost:5000`)
2. Upload a `.log` file
3. Click **Analyze**
4. View:

   * Failed login attempts
   * Error count
   * IP activity
   * Suspicious IPs

---

## ⚠️ Example Output

```
Failed Logins: 28  
Error Count: 3  

IP Activity:
192.168.1.10 → 13  
172.16.0.5 → 6  
185.220.101.1 → 9  

⚠ Suspicious IPs:
192.168.1.10  
172.16.0.5  
185.220.101.1  
```

---

## 🛠 Tech Stack

* Python
* Flask
* Regular Expressions (Regex)
* HTML/CSS

---

## 🔍 How It Works

* Reads uploaded log file
* Scans each line for:
  * “failed” → login attempts
  * “error” → system issues
  * IP patterns using regex
* Counts occurrences of each IP
* Flags IPs with more than 5 entries as suspicious

---

## ⭐ License

Open-source and free to use for educational purposes.
