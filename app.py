from predict import evaluate_document
from flask import Flask, request, jsonify, render_template
import json
import os
import base64
from io import BytesIO
from PIL import Image
import pytesseract
from main import app

app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['TEXT_FOLDER'] = 'maintext'


@app.route('/page2')
def page2():
    return render_template('page2.html')

@app.route('/get_questions', methods=['GET'])
def get_questions():
    questions = [f for f in os.listdir(app.config['TEXT_FOLDER']) if f.endswith('.txt')]
    return jsonify({'questions': questions})

@app.route('/process_image', methods=['POST'])
def process_image():
    data = request.get_json()
    question = data['question']
    image_data = data['imageData']
    
    # Decode the image data
    image_data = image_data.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    
    # Convert bytes to a PIL Image
    image = Image.open(BytesIO(image_bytes))
    
    # Extract text from the image using Tesseract OCR
    predict_text = pytesseract.image_to_string(image)
    
    # Load the corresponding main text
    text_file_path = os.path.join(app.config['TEXT_FOLDER'], question)
    with open(text_file_path, 'r') as f:
        main_text = f.read()
    
    # Load marks from JSON file
    marks_file_path = os.path.join(app.config['TEXT_FOLDER'], 'marks.json')
    with open(marks_file_path, 'r') as f:
        marks_data = json.load(f)
        MAX_POINTS = marks_data.get(question)
       
    marks = evaluate_document(main_text, predict_text, MAX_POINTS)
    print(marks)
    
    return jsonify({'marks': marks})

@app.route('/complete_evaluation', methods=['POST'])
def complete_evaluation():
    data = request.get_json()
    usn = data['usn']
    total_marks = data['totalMarks']
    
    # Save to CSV file
    with open('evaluation_results.csv', 'a') as f:
        f.write(f"{usn},{total_marks}\n")
    
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
