# AI Tools Collection

A collection of 6 AI-powered tools with both CLI and Gradio web UI.

## Tools

| # | Tool | Description | Library |
|---|------|-------------|---------|
| 1 | **Image Classifier** | Classify images using MobileNetV2 | TensorFlow/Keras or PyTorch |
| 2 | **Text Summarizer** | Extractive text summarization | sumy (LSA) |
| 3 | **Sentiment Analyzer** | Detect positive/negative/neutral sentiment | TextBlob |
| 4 | **QR Generator** | Generate QR codes from text/URLs | qrcode |
| 5 | **Language Detector** | Detect language of text snippets | langdetect |
| 6 | **Chatbot** | Simple rule-based conversational bot | regex + random |

## Setup

```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

## Usage

### CLI Menu (default)
```bash
python main.py
```

### Gradio Web UI
```bash
python main.py --gradio
```

### Individual tools
```bash
python -m tools.image_classifier path/to/image.jpg
python -m tools.sentiment_analyzer "I love this!"
python -m tools.text_summarizer "Long text to summarize..."
python -m tools.qr_generator "https://example.com" output.png
python -m tools.language_detector "Bonjour le monde"
python -m tools.chatbot
```

## Tech Stack

Python, TensorFlow/PyTorch, Gradio, TextBlob, sumy, langdetect, qrcode
