from transformers import Trainer, TrainingArguments, AutoTokenizer, AutoModelForSequenceClassification
import pandas as pd
from datasets import Dataset

def load_data(csv_file):
    df = pd.read_csv(csv_file)
    return df

def convert_to_dataset(df):
    dataset = Dataset.from_pandas(df)
    return dataset

def main():
    data_file = 'data/sentiment_data.csv'
    df = load_data(data_file)
    df['label'] = df['label'].apply(lambda x: 1 if x == 'POSITIVE' else 0)
    dataset = convert_to_dataset(df)
    
    model_name = 'distilbert-base-uncased'
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)
    
    def tokenize_function(examples):
        return tokenizer(examples['text'], padding='max_length', truncation=True)
    
    tokenized_datasets = dataset.map(tokenize_function, batched=True)
    
    training_args = TrainingArguments(
        output_dir='results',
        num_train_epochs=3,
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        warmup_steps=500,
        weight_decay=0.01,
        logging_dir='logs',
    )
    
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_datasets,
    )
    
    trainer.train()
    
    # Save the model
    model.save_pretrained('results/fine-tuned-model')
    tokenizer.save_pretrained('results/fine-tuned-model')

if __name__ == "__main__":
    main()
