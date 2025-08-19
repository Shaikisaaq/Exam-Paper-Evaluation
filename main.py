from flask import render_template, request, jsonify
import os
import base64
from PIL import Image
import pytesseract
import json
import shutil
from authentication import app

app.config['UPLOAD_FOLDER'] = 'uploads'  # Image folder path
app.config['TEXT_FOLDER'] = 'maintext'  # Text folder path



@app.route('/page1')
def page1():
    return render_template('page1.html')

def clear_and_create_folder(folder_path):
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
    os.makedirs(folder_path)

@app.route('/upload_images', methods=['POST'])
def upload_images():
    data = request.json
    images = data['images']
    marks = data['descriptions']
    print(marks)
    
    # Clear and recreate folders
    clear_and_create_folder(app.config['UPLOAD_FOLDER'])
    clear_and_create_folder(app.config['TEXT_FOLDER'])
    
    filenames = []
    question_texts = {}

    for i, image_data in enumerate(images):
        image_data = image_data.split(',')[1]
        image = base64.b64decode(image_data)
        filename = f"question_{i+1}.png"

        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        with open(filepath, 'wb') as f:
            f.write(image)
        filenames.append(filename)

        # Extract text from the image using Tesseract OCR
        image_pil = Image.open(filepath)
        extracted_text = pytesseract.image_to_string(image_pil)
        
        # Save extracted text to a file
        text_filename = f"question_{i+1}.txt"
        question_texts[text_filename] = int(marks[i])
        text_filepath = os.path.join(app.config['TEXT_FOLDER'], text_filename)
        with open(text_filepath, 'w') as text_file:
            text_file.write(extracted_text)
        
        # Map description to the question name

    # Save the descriptions mapping to a JSON file
    json_filepath = os.path.join(app.config['TEXT_FOLDER'], 'marks.json')
    with open(json_filepath, 'w') as json_file:
        json.dump(question_texts, json_file)

    return jsonify({"status": "success", "filenames": filenames})

@app.route('/upload_from_storage', methods=['POST'])
def upload_from_storage():
    data = request.json
    images = data['images']
    marks = data['descriptions']
    print(marks)
    
    # Clear and recreate folders
    clear_and_create_folder(app.config['UPLOAD_FOLDER'])
    clear_and_create_folder(app.config['TEXT_FOLDER'])
    
    filenames = []
    question_texts = {}

    for i, image_data in enumerate(images):
        image_data = image_data.split(',')[1]
        image = base64.b64decode(image_data)
        filename = f"question_{i+1}.png"
        question_texts[filename] = marks[i]
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        with open(filepath, 'wb') as f:
            f.write(image)
        filenames.append(filename)

        # Extract text from the image using Tesseract OCR
        image_pil = Image.open(filepath)
        extracted_text = pytesseract.image_to_string(image_pil)
        
        # Save extracted text to a file
        text_filename = f"question_{i+1}.txt"
        text_filepath = os.path.join(app.config['TEXT_FOLDER'], text_filename)
        with open(text_filepath, 'w') as text_file:
            text_file.write(extracted_text)
        
        # Map description to the question name

    # Save the descriptions mapping to a JSON file
    json_filepath = os.path.join(app.config['TEXT_FOLDER'], 'marks.json')
    with open(json_filepath, 'w') as json_file:
        json.dump(question_texts, json_file)

    return jsonify({"status": "success", "filenames": filenames})

if __name__ == '__main__':
    app.run(debug=True)


