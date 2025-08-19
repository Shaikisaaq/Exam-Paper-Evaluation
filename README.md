# Exam Paper Evaluation System

A Flask web application that uses machine learning to automatically evaluate exam papers and analyze student sentiment.

## Features

- Automated exam paper evaluation
- Sentiment analysis of student responses
- User authentication and secure login
- Web-based interface for easy use
- Machine learning models for text classification

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Shaikisaaq/Exam-Paper-Evaluation.git
cd Exam-Paper-Evaluation
```

2. Install dependencies:
```bash
pip install flask scikit-learn nltk pandas numpy
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and go to `http://localhost:5000`

## How to Use

1. Login to the system
2. Upload exam papers or enter text responses
3. Click "Evaluate" to analyze the content
4. View results including scores and sentiment analysis

## Project Structure

```
├── app.py              # Main Flask application
├── models/             # Trained ML models
├── templates/          # HTML templates
├── static/             # CSS and JavaScript files
└── requirements.txt    # Dependencies
```

## Technologies Used

- Flask (Web framework)
- Scikit-learn (Machine learning)
- NLTK (Natural language processing)
- HTML/CSS/JavaScript (Frontend)

