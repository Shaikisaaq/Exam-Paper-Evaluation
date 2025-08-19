from transformers import pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.tokenize import word_tokenize
import nltk

MODEL_DIR = 'results/fine-tuned-model'

def preprocess_text(text):
    tokens = word_tokenize(text.lower())
    return ' '.join(tokens)

def load_model():
    return pipeline('sentiment-analysis', model=MODEL_DIR, tokenizer=MODEL_DIR)

def get_sentiment_score(text, sentiment_model):
    sentiment = sentiment_model(text)
    if sentiment[0]['label'] == 'POSITIVE':
        return 1
    elif sentiment[0]['label'] == 'NEGATIVE':
        return -1
    else:
        return 0

def calculate_similarity(text1, text2):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([text1, text2])
    return cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

def evaluate_document(main_doc, predict_doc, max_points):
    sentiment_model = load_model()
    main_doc = preprocess_text(main_doc)
    predict_doc = preprocess_text(predict_doc)
    
    main_sentiment = get_sentiment_score(main_doc, sentiment_model)
    predict_sentiment = get_sentiment_score(predict_doc, sentiment_model)
    
    similarity = calculate_similarity(main_doc, predict_doc)
    sentiment_score = abs(main_sentiment - predict_sentiment)
    final_score = (similarity * (max_points - sentiment_score))
    
    return final_score

def read_text_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read().strip()

def main():
    sentiment_model = load_model()
    
    main_text = read_text_file('data/main.txt')
    predict_text = read_text_file('data/predict.txt')
    MAX_POINTS=6
    
    score = evaluate_document(main_text, predict_text, MAX_POINTS)
    print(f"Evaluation Score: {score:.2f}")

if __name__ == "__main__":
    main()
