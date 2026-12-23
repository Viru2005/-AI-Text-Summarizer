# AI Text Summarizer

An AI-powered text summarization application that converts lengthy articles and documents into shorter, meaningful summaries using Natural Language Processing.

## Project Overview

The AI Text Summarizer uses a pretrained DistilBART model from Hugging Face to generate concise summaries while preserving important information from the original text.

This project was developed as part of the NEXIS SOLUTIONS LLM Development Learning Program.

## Features

- Generates summaries from lengthy text.
- Allows users to adjust summary length.
- Provides an interactive web interface using Streamlit.
- Validates empty and short text inputs.
- Handles excessively long input.
- Displays original and summary word counts.
- Includes five sample documents for model evaluation.

## Technologies Used

- Python 3.11
- Hugging Face Transformers
- DistilBART
- PyTorch
- Streamlit
- Pandas
- Jupyter Notebook

## AI Model

**Model:** `sshleifer/distilbart-cnn-12-6`

The model is a pretrained DistilBART model fine-tuned for text summarization using the CNN/DailyMail dataset.

## Project Structure

```text
AI_Text_Summarizer/
│
├── AI_Text_Summarizer.ipynb
├── app.py
├── summarizer.py
├── evaluation.py
├── evaluation_results.txt
├── requirements.txt
├── README.md
│
├── assignment/
│   └── Assignment_Report.md
│
└── screenshots/
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI_Text_Summarizer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

The pretrained model will be downloaded automatically the first time it is loaded if it is not already cached.

## Model Evaluation

The model was tested using five documents covering:

1. Artificial Intelligence
2. Climate Change
3. Machine Learning
4. Renewable Energy
5. Cybersecurity

### Evaluation Results

- Total test documents: 5
- Broadly accurate summaries: 4
- Summaries needing correction: 1

One summary contained a factual error involving supervised and unsupervised learning.

The results were assessed through manual review, not an automated accuracy metric.

## Project Files

| File | Description |
|---|---|
| `app.py` | Streamlit web application |
| `summarizer.py` | AI summarization logic |
| `evaluation.py` | Evaluation using five test documents |
| `AI_Text_Summarizer.ipynb` | Jupyter Notebook implementation |
| `requirements.txt` | Project dependencies |

## Limitations

- Generated summaries may occasionally contain factual errors.
- Processing time depends on the computer's hardware.
- Very long input text may be truncated by the model.

## Conclusion

This project demonstrates how pretrained language models can be used to summarize lengthy text. It also provides practical experience with Python, NLP, Hugging Face Transformers, PyTorch and Streamlit.