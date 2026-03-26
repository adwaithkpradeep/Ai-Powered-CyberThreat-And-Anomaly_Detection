# 🛡️ AI Powered Cyber Threat & Anomaly Detection

## 📌 Overview

AI Powered Cyber Threat & Anomaly Detection is a multi-layered cybersecurity platform that uses Artificial Intelligence and Machine Learning to detect malicious activities in real-time.

The system integrates multiple security modules including malware detection, network packet analysis, intrusion detection, and password security into a unified dashboard with a centralized threat score.

---

## 🚀 Features

### 🦠 Behavioral Malware Detection

* Real-time file system monitoring
* Detects:

  * Mass file deletion (ransomware behavior)
  * Rapid file modification
  * Suspicious file extensions
  * High entropy (encrypted/malicious files)
* Dynamic risk scoring system

---

### 🌐 Network Packet Analyzer

* Analyzes `.pcapng` / `.csv` files
* Detects:

  * Network anomalies using Isolation Forest
  * Suspicious IP behavior
  * Traffic spikes
* Generates:

  * Protocol distribution charts
  * Traffic timeline
  * AI-based network risk score
  * Downloadable PDF reports

---

### 🛡️ Mini-SOC Intrusion Detection System

* Analyzes authentication logs
* Detects:

  * Brute-force attacks
  * Credential stuffing
  * Suspicious login activity
  * Geo-location anomalies
* Generates SOC threat score and reports

---

### 🔐 Password Security Module

* Password strength analysis
* Entropy-based evaluation
* Crack time estimation
* Secure password generation

---

### 📊 Central AI Threat Dashboard

* Aggregates results from all modules
* Displays real-time threat score
* Visual analytics and alerts

---

## 🧠 Technologies Used

* **Backend:** Flask (Python)
* **Frontend:** HTML, CSS, JavaScript
* **Machine Learning:** Isolation Forest (Scikit-learn)
* **Data Processing:** Pandas, NumPy
* **Packet Analysis:** Scapy
* **Visualization:** Matplotlib
* **Report Generation:** FPDF

---

## ⚙️ System Architecture

1. **Data Collection**

   * Network packets
   * System files
   * Authentication logs

2. **Data Preprocessing**

   * Cleaning and feature extraction

3. **Security Modules**

   * Malware Detection
   * Network Analyzer
   * Mini-SOC IDS

4. **AI Detection Layer**

   * Isolation Forest
   * Statistical analysis
   * Entropy-based detection

5. **Risk Scoring Engine**

   * Aggregates module outputs
   * Generates unified threat score

6. **Dashboard & Alerts**

   * Displays results and visual insights

---

## 🤖 Machine Learning Approach

The system uses **Isolation Forest**, an unsupervised anomaly detection algorithm.

* Detects unusual patterns without labeled data
* Efficient for real-time systems
* Identifies unknown (zero-day) threats

---

## 📂 Project Structure

```
AI_CYBER_THREAT_PLATFORM/
│
├── app.py
├── requirements.txt
├── modules/
│   ├── malware_logic.py
│   ├── packet_logic.py
│   ├── password_logic.py
│   ├── soc_logic.py
│
├── templates/
├── static/
├── uploads/
├── reports/
```

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## 📌 Use Case

* Cybersecurity monitoring systems
* SOC (Security Operations Center)
* Network traffic analysis
* Malware detection systems
* Educational and research purposes

---

## 🔮 Future Scope

* Deep Learning-based threat detection
* Automated response system
* Cloud-based threat intelligence
* Real-time distributed monitoring
* Role-Based Access Control (RBAC)

---

## 📄 License

This project is developed for academic and research purposes.

---

## 👨‍💻 Authors
* K Nikhilesh
* Adwaith K Pradeep


---

## ⭐ Acknowledgement

This project is inspired by modern cybersecurity practices and anomaly detection techniques using AI/ML.
