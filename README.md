🚀 Lab 1: CI/CD with Docker, GitHub Actions & Email Alerts

Subject Code: PUSDSBAMAJ M5P2
Course: B.Sc. Semester 5 – SET-1
Lab Title: GitHub + GitHub Actions + Docker + Email Alerts
Student Name: Nikhil Vyas
GitHub Username: Mr-Demonshady

📌 Objective

The objective of this lab is to build a complete CI/CD pipeline for a Python application using:

Docker for containerization

GitHub Actions for Continuous Integration

Logging and Email Alerts for error monitoring

The pipeline automatically builds and validates the application on every push, and sends an email alert whenever a runtime error occurs.

🗂️ Project Structure
lab1-cicd/
│
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI workflow
│
├── app.py                  # Python application with logging & email alerts
├── Dockerfile              # Docker configuration
├── requirements.txt        # Dependencies
├── app.log                 # Application logs (ignored in git)
├── .gitignore              # Ignored files
└── README.md               # Project documentation

🧪 Python Application

The application is written in Python

Logging is enabled using the built-in logging module

Errors are intentionally triggered for testing using an environment variable FORCE_ERROR

On error:

The error is logged

An email alert is sent automatically

Key Features:

Console logging

File logging (app.log)

Email alerts using Gmail SMTP

📧 Email Alerts Configuration

Email alerts are sent using Gmail SMTP with an App Password.

Environment Variables Used:

SMTP_HOST → smtp.gmail.com

SMTP_PORT → 587

SMTP_USER → Gmail address

SMTP_PASS → Gmail App Password

ALERT_TO → Receiver email

FORCE_ERROR → Triggers error when set to 1

Credentials are never hardcoded and are passed securely as environment variables.

🐳 Docker Setup

The application is containerized using Docker.

Dockerfile Highlights:

Uses python:3.9-slim base image

Installs dependencies

Copies application code

Runs app.py

Docker Commands Used:
docker build -t lab1-cicd .
docker run --rm lab1-cicd


To trigger an error and send an email:

docker run --rm -e SMTP_HOST=smtp.gmail.com -e SMTP_PORT=587 \
-e SMTP_USER=your_email@gmail.com -e SMTP_PASS=your_app_password \
-e ALERT_TO=your_email@gmail.com -e FORCE_ERROR=1 lab1-cicd

🔄 GitHub Actions (CI/CD Pipeline)

A GitHub Actions workflow is configured to run on every push.

CI Workflow Steps:

Checkout code

Set up Python

Run Python syntax check

Build Docker image

Workflow File:

.github/workflows/ci.yml

Result:

Pipeline runs automatically on push

Successful build is shown with a green tick in GitHub Actions

✅ Output & Verification

The following were successfully verified:

Docker image builds without errors

Container runs successfully

Forced error generates logs

Email alert is received in Gmail

GitHub Actions pipeline runs successfully

📸 Deliverables

Working Python application

Dockerized application

Email alert on application error

GitHub Actions CI pipeline

Public GitHub repository

🏁 Conclusion

This lab demonstrates a complete CI/CD workflow using modern DevOps tools.
The application is containerized, continuously integrated using GitHub Actions, and monitored using logs and email alerts, fulfilling all lab requirements.

🔗 GitHub Repository Link

👉 https://github.com/Mr-Demonshady/lab1-cicd
