import sys
import json

try:
    from sumy.parsers.plaintext import PlaintextParser
    from sumy.nlp.tokenizers import Tokenizer
    from sumy.summarizers.lsa import LsaSummarizer as Summarizer
    HAS_SUMY = True
except ImportError:
    HAS_SUMY = False


def summarize(text, num_sentences=3):
    if not HAS_SUMY:
        return {"error": "sumy not installed. Install with: pip install sumy"}
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = Summarizer()
    summary_sentences = list(summarizer(parser.document, num_sentences))
    summary = " ".join(str(s) for s in summary_sentences)
    original_length = len(text.split())
    summary_length = len(summary.split())
    return {
        "summary": summary,
        "original_length": original_length,
        "summary_length": summary_length,
        "compression_ratio": round(1 - (summary_length / original_length if original_length else 0), 2),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m tools.text_summarizer <text>")
        sys.exit(1)
    text = " ".join(sys.argv[1:])
    result = summarize(text)
    print(json.dumps(result, indent=2))
