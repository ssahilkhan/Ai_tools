#!/usr/bin/env python3
import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

try:
    import gradio as gr
    HAS_GRADIO = True
except ImportError:
    HAS_GRADIO = False

from tools.image_classifier import classify as classify_image
from tools.text_summarizer import summarize
from tools.sentiment_analyzer import analyze_sentiment
from tools.qr_generator import generate_qr
from tools.language_detector import detect_language
from tools.chatbot import get_response as chatbot_response


def cli_menu():
    options = {
        "1": ("Classify Image", classify_image_cli),
        "2": ("Summarize Text", summarize_cli),
        "3": ("Analyze Sentiment", sentiment_cli),
        "4": ("Generate QR Code", qr_cli),
        "5": ("Detect Language", lang_cli),
        "6": ("Chat with Bot", chat_cli),
        "7": ("Exit", None),
    }
    while True:
        print("\n" + "=" * 50)
        print("  AI TOOLS COLLECTION")
        print("=" * 50)
        for key, (name, _) in options.items():
            print(f"  {key}. {name}")
        print("=" * 50)
        choice = input("Select an option: ").strip()
        if choice in options:
            if choice == "7":
                print("Goodbye!")
                break
            options[choice][1]()
        else:
            print("Invalid option. Try again.")


def classify_image_cli():
    path = input("Enter image path: ").strip()
    if not os.path.isfile(path):
        print(f"File not found: {path}")
        return
    result = classify_image(path)
    if "error" in result:
        print(f"Error: {result['error']}")
        return
    print(f"\nEngine: {result['engine']}")
    for p in result["predictions"]:
        print(f"  {p['description']}: {p['probability']:.2%}")


def summarize_cli():
    print("Enter text (finish with empty line):")
    lines = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)
    text = " ".join(lines)
    result = summarize(text)
    if "error" in result:
        print(f"Error: {result['error']}")
        return
    print(f"\nSummary: {result['summary']}")
    print(f"Compression: {result['compression_ratio']:.0%}")


def sentiment_cli():
    text = input("Enter text: ").strip()
    result = analyze_sentiment(text)
    if "error" in result:
        print(f"Error: {result['error']}")
        return
    print(f"\nSentiment: {result['label']}")
    print(f"Polarity: {result['polarity']}")
    print(f"Subjectivity: {result['subjectivity']}")


def qr_cli():
    data = input("Enter data for QR code: ").strip()
    output = input("Output filename (default: qr_code.png): ").strip() or "qr_code.png"
    result = generate_qr(data, output)
    if "error" in result:
        print(f"Error: {result['error']}")
        return
    print(f"QR code saved to: {result['output_path']}")


def lang_cli():
    text = input("Enter text: ").strip()
    result = detect_language(text)
    if "error" in result:
        print(f"Error: {result['error']}")
        return
    print(f"\nDetected language: {result['detected_language']} ({result['language_code']})")
    for p in result["probabilities"][:3]:
        print(f"  {p['language']}: {p['probability']:.1%}")


def chat_cli():
    from tools.chatbot import chat
    chat()


def build_gradio_ui():
    with gr.Blocks(title="AI Tools Collection", theme=gr.themes.Soft()) as ui:
        gr.Markdown("# AI Tools Collection")

        with gr.Tab("Image Classifier"):
            with gr.Row():
                img_input = gr.Image(type="pil", label="Upload Image")
                img_output = gr.JSON(label="Predictions")
            img_btn = gr.Button("Classify")
            img_btn.click(
                fn=lambda img: classify_image(img) if img else {"error": "No image provided"},
                inputs=img_input,
                outputs=img_output,
            )

        with gr.Tab("Text Summarizer"):
            txt_input = gr.Textbox(label="Text", lines=8, placeholder="Paste text here...")
            txt_output = gr.JSON(label="Summary Result")
            txt_btn = gr.Button("Summarize")
            txt_btn.click(fn=summarize, inputs=txt_input, outputs=txt_output)

        with gr.Tab("Sentiment Analyzer"):
            sent_input = gr.Textbox(label="Text", lines=4, placeholder="Enter text...")
            sent_output = gr.JSON(label="Sentiment Analysis")
            sent_btn = gr.Button("Analyze")
            sent_btn.click(fn=analyze_sentiment, inputs=sent_input, outputs=sent_output)

        with gr.Tab("QR Generator"):
            qr_data = gr.Textbox(label="Data", placeholder="Enter text or URL...")
            qr_filename = gr.Textbox(label="Output filename", value="qr_code.png")
            qr_output = gr.JSON(label="Result")
            qr_btn = gr.Button("Generate QR")
            qr_btn.click(fn=generate_qr, inputs=[qr_data, qr_filename], outputs=qr_output)

        with gr.Tab("Language Detector"):
            lang_input = gr.Textbox(label="Text", lines=4, placeholder="Enter text...")
            lang_output = gr.JSON(label="Detection Result")
            lang_btn = gr.Button("Detect")
            lang_btn.click(fn=detect_language, inputs=lang_input, outputs=lang_output)

        with gr.Tab("Chatbot"):
            chat_input = gr.Textbox(label="Your message", placeholder="Say something...")
            chat_output = gr.Textbox(label="Response", interactive=False)
            chat_btn = gr.Button("Send")
            chat_btn.click(fn=chatbot_response, inputs=chat_input, outputs=chat_output)

    return ui


def main():
    if HAS_GRADIO and len(sys.argv) > 1 and sys.argv[1] in ("--gradio", "--ui", "--gui"):
        ui = build_gradio_ui()
        ui.launch(share=False)
    else:
        print("Starting CLI mode. Use --gradio for web UI.")
        cli_menu()


if __name__ == "__main__":
    main()
