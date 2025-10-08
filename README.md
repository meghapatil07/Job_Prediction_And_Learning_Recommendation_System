🎯 CareerPath AI - Job Role Prediction & Learning Recommendation System

Technologies: Python · Streamlit · OpenAI · SQLite · Scikit-learn

An intelligent career guidance platform that combines machine learning with AI-powered recommendations to predict job roles and provide comprehensive learning roadmaps for career development.

📋 Project Overview

CareerPath AI is a career guidance system that helps individuals discover their ideal career paths using data-driven predictions. It provides personalized learning roadmaps to achieve career goals by combining traditional machine learning with modern AI technologies.

🚀 How to Run the Project
Prerequisites

Python 3.8 or higher

pip (Python package installer)

Step 1: Clone the Repository
git clone https://github.com/meghapatil07/Job-Role-Prediction-and learning-Recommendation-system.git
cd CareerPath-AI-Job-Role-Prediction

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Run the Application
streamlit run ui.py

Step 4: Access the Application

Open http://localhost:8501
 in your browser.

Optional: Enable AI-Generated Roadmaps

Add your OpenAI API key using either environment variables or config.py.

🎯 What This Project Does

✅ Career Prediction: Predicts the most suitable job role based on 20+ parameters
✅ Learning Roadmaps: Generates phase-wise learning plans
✅ Resource Recommendations: Suggests courses, books, and certifications
✅ Progress Tracking: Saves user profiles and history
✅ Career Exploration: Suggests 3 related career options

🛠️ Technologies Used
Component	Technology	Purpose
Frontend	Streamlit	Web UI and interactivity
ML Model	Scikit-learn (Decision Tree)	Career prediction
Data Handling	Pandas, NumPy	Feature engineering & preprocessing
AI Integration	OpenAI GPT-4o-mini	Personalized roadmaps & career advice
Database	SQLite	User authentication & history
Security	Hashlib	Password hashing
🧩 System Architecture

Data Flow:
User Input → ML Model → Job Prediction → AI Roadmap Generation → Results Display

Components:

├── Frontend (Streamlit)
│   ├── Landing Page
│   ├── Authentication System
│   ├── Prediction Interface
│   ├── Dashboard
│   └── Results Display
├── Backend
│   ├── ML Prediction Engine
│   ├── AI Content Generation
│   ├── Database Operations
│   └── Session Management
└── Data Layer
    ├── SQLite Database
    ├── ML Model (pkl)
    └── Dataset

🔬 Development Phases

Data Analysis & Model Building

Processed 6,903 profiles

Used Decision Tree (95% accuracy)

Feature encoding & cross-validation

Web Application Development

Built with Streamlit

Implemented login/register, prediction storage

AI Integration

Used OpenAI GPT-4o-mini for roadmaps

Added fallback offline roadmaps

Security & Optimization

Input validation, password hashing

Caching & performance tuning

📊 Machine Learning Details

Algorithm: Decision Tree Classifier

Accuracy: 95%+

Dataset: 6,903 career profiles

Features: Skills, experience, preferences, background

Predicted Roles (12 total):
Software Engineer · Data Scientist · DevOps Engineer · Product Manager · Mobile Developer · Security Analyst · Database Administrator · Network Engineer · QA Tester · Technical Writer · System Administrator · Business Analyst

🤖 AI-Powered Features

Generates learning roadmaps, project ideas, and resource libraries

Provides market insights and career progression paths

Uses prompt engineering for specific, structured outputs

🎨 User Interface Design

Bright modern theme with high contrast

Responsive layout with smooth navigation

Multiple pages: Landing, Prediction, Dashboard, Results

🔒 Security Measures

Passwords hashed using SHA-256

SQL injection prevention

Environment variables for API keys

Safe session management

🎓 Learning Outcomes

Skills Demonstrated:

Machine Learning & Model Deployment

Full-stack Web Development with Streamlit

LLM API Integration

Database & Security Implementation

Technologies Mastered:
Python · Pandas · NumPy · Scikit-learn · Streamlit · OpenAI API · SQLite

💡 Future Enhancements

Add deep learning models

Improve UI responsiveness

Advanced prompt tuning for better AI responses

Integration with cloud storage

👩‍💻 Developers

Project developed collaboratively as part of an AI & ML initiative.
Focus areas: Machine Learning · AI Integration · Web Application Development

🙏 Acknowledgments

OpenAI for the language model

Streamlit for the framework

Scikit-learn and Python community for ML tools

Career Guidance research for conceptual insights.
