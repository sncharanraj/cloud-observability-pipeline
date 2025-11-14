# Cloud Observability Pipeline

A complete end‑to‑end observability system built with **FastAPI**, **MongoDB**, **Python agents**, and a **Streamlit dashboard**. This project demonstrates how real production systems collect logs, ingest metrics, and visualize service performance.

---

## 🚀 Overview

This project simulates a modern cloud backend observability workflow:

* **Metrics Agent** → Collects CPU, RAM, Disk, Network usage
* **Log Generator** → Simulates microservices emitting logs
* **FastAPI Backend** → Central ingestion for logs and metrics
* **MongoDB** → Structured storage
* **Streamlit Dashboard** → Real‑time visualization and filtering

It mirrors real observability stacks found in cloud engineering roles.

---

## 📐 Architecture

```
          +-------------------+
          |  Metrics Agent    |
          | (psutil)          |
          +---------+---------+
                    |
                    v
              +-----+------+
              | FastAPI    |
              | Backend    |
              +-----+------+
                    |
                    v
              +-----+------+
              |  MongoDB   |
              +-----+------+
                    |
                    v
          +---------+---------+
          |  Streamlit UI     |
          |  (Dashboard)      |
          +-------------------+
```

---

## 📦 Tech Stack

* **Python**
* **FastAPI**
* **MongoDB** (Docker)
* **Streamlit**
* **psutil**
* **Uvicorn**
* **Docker** (for MongoDB)

---

## 🧩 Components

### **1. Metrics Agent (`metrics-agent/agent.py`)**

* Collects CPU, RAM, Disk, Network stats using `psutil`
* Sends JSON to `/metrics` endpoint every few seconds

### **2. Log Generator (`sample-app/send_logs.py`)**

* Randomly generates logs
* Mimics microservices like `auth-service`, `payment-service`, `upload-service`

### **3. FastAPI Backend (`backend/app.py`)**

Endpoints:

```http
POST /metrics  → store metrics
POST /logs     → store logs
```

* Validates using Pydantic models
* Stores in MongoDB

### **4. MongoDB (Docker)**

Run using:

```bash
docker run -d -p 27017:27017 --name mongo-db mongo
```

### **5. Streamlit Dashboard (`dashboard/dashboard.py`)**

Features:

* Overview tab
* System metrics analytics
* Logs with filters (service, level, time range)
* Auto-refresh
* Trend charts

---

## 🛠️ Project Structure

```
cloud-observability-pipeline/
│
├── backend/
│   ├── app.py
│   ├── models.py
│   └── requirements.txt
│
├── metrics-agent/
│   ├── agent.py
│   └── requirements.txt
│
├── sample-app/
│   └── send_logs.py
│
├── dashboard/
│   ├── dashboard.py
│   └── requirements.txt
│
└── README.md
```

---

## ▶️ How to Run the Full System

### **1. Start MongoDB**

```bash
docker run -d -p 27017:27017 --name mongo-db mongo
```

### **2. Run the Backend**

```bash
cd backend
source .venv/bin/activate
uvicorn app:app --host 0.0.0.0 --port 8000
```

### **3. Start Metrics Agent**

```bash
cd metrics-agent
source .venv/bin/activate
python3 agent.py
```

### **4. Start Log Generator**

```bash
cd sample-app
python3 send_logs.py
```

### **5. Run Streamlit Dashboard**

```bash
cd dashboard
source .venv/bin/activate
streamlit run dashboard.py
```

Dashboard URL:

```
http://localhost:8501
```

---

## 🔍 Dashboard Features

* Real-time charts (CPU, RAM, Disk, Network)
* Latest system metrics
* Logs table with filters
* Time-range filtering (5m, 30m, 1h, 24h)
* Auto-refresh (configurable)
* Clean tab-based layout

---

## 📘 About

This project demonstrates:

* Cloud backend observability concepts
* Metrics/log ingestion pipelines
* API design using FastAPI
* Dashboarding and analytics using Streamlit
* Working with MongoDB for realtime workloads

Designed for learning modern cloud backend development and observability engineering.
