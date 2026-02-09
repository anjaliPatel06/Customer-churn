# 📊 Customer Churn Prediction System

An end-to-end Machine Learning project to predict whether a customer will churn or not using FastAPI (Backend) and Streamlit (Frontend).

---

## 🚀 Features
- Customer churn prediction using ML model
- FastAPI backend REST API
- Streamlit interactive UI
- Docker containerization
- Ready for cloud deployment

---

## 🛠 Tech Stack
- Python
- FastAPI
- Streamlit
- Scikit-learn
- Pandas
- Docker

---

## 📂 Project Structure
```
Customer-churn-project/
│
├ backend/
│   ├ main.py
│   ├ model/
│   └ requirements.txt
│
├ frontend/
│   ├ app.py
│   └ requirements.txt
│
├ Dockerfile
└ README.md
```

---

## 🚀 How To Run The Project

### 🔹 Clone Repository
```bash
git clone https://github.com/your-username/customer-churn-project.git
cd customer-churn-project
```

---

### 🔹 Create Docker Network
```bash
docker network create churn-network
```

---

### 🔹 Build Backend
```bash
docker build -t churn-backend ./backend
```

---

### 🔹 Run Backend
```bash
docker run -d \
-p 8000:8000 \
--name backend-container \
--network churn-network \
churn-backend
```

---

### 🔹 Build Frontend
```bash
docker build -t churn-frontend ./frontend
```

---

### 🔹 Run Frontend
```bash
docker run -d \
-p 8501:8501 \
--name frontend-container \
--network churn-network \
-e API_URL=http://backend-container:8000/predict \
churn-frontend
```

---

## 🌐 Access Application

### Backend API Docs
```
http://localhost:8000/docs
```

### Frontend UI
```
http://localhost:8501
```

---

## 💻 Run Locally (Without Docker)

### Backend
```bash
cd backend
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
streamlit run app.py
```
