# Mini Project 1: AI Text Summarizer

**Organization:** NEXIS SOLUTIONS  
**Program:** LLM Development Learning Program  
**Project:** AI Text Summarizer

## 1. Objective

The objective of this project is to develop an AI-powered text summarization application that converts lengthy text into shorter, meaningful summaries while preserving the main information.

## 2. Technologies Used

- Python 3.11
- Hugging Face Transformers
- DistilBART CNN/DailyMail model
- PyTorch
- Streamlit

## 3. Model Used

**Model:** `sshleifer/distilbart-cnn-12-6`

DistilBART is a distilled version of the BART model fine-tuned for text summarization using the CNN/DailyMail dataset. It uses natural language processing to identify important information and generate concise summaries.

## 4. Project Features

1. Accepts text input from users.
2. Generates an AI-based summary.
3. Allows users to adjust the summary length.
4. Displays the original and summarized word counts.
5. Handles empty input.
6. Validates text that is too short.
7. Restricts excessively long input.

## 5. Implementation

The project is divided into three main Python files:

- **summarizer.py:** Loads the pretrained model and contains the summarization function.
- **app.py:** Provides the interactive Streamlit web interface.
- **evaluation.py:** Tests the model using five sample documents.

The summarization pipeline uses deterministic generation with `do_sample=False`. The minimum and maximum output lengths control the summary length in tokens.

## 6. Testing

The application was tested with:

- Empty text input.
- Text containing fewer than 40 words.
- Excessively long input.
- A valid article about Artificial Intelligence.
- Five sample documents covering different topics.

## 7. Model Evaluation

Five sample documents were evaluated:

1. Artificial Intelligence
2. Climate Change
3. Machine Learning
4. Renewable Energy
5. Cybersecurity

Four summaries were assessed as broadly accurate. One summary contained a factual error related to supervised and unsupervised learning.

This evaluation was a manual review of the generated summaries, not an automated factual accuracy measurement.

## 8. Limitations

- The model may occasionally generate inaccurate information.
- Summary quality depends on the input text.
- Processing can take time on systems without a GPU.
- The model may truncate very long input text.

## 9. Conclusion

The AI Text Summarizer successfully generates concise summaries from lengthy text using a pretrained language model. The project demonstrates the practical use of Large Language Models, Hugging Face Transformers, PyTorch and Streamlit.

The evaluation also highlights the importance of checking generated summaries for factual accuracy.