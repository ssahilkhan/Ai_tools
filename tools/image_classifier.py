import sys
import io
import json
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

try:
    import numpy as np
except ImportError:
    np = None

try:
    import tensorflow as tf
    from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
    HAS_TF = True
except ImportError:
    HAS_TF = False

try:
    import torch
    import torchvision.transforms as transforms
    import torchvision.models as models
    from torchvision.models import MobileNet_V2_Weights
    HAS_TORCH = False
except ImportError:
    HAS_TORCH = False


def load_image(image_source):
    if isinstance(image_source, (str, Path)):
        img = Image.open(image_source).convert("RGB")
    elif isinstance(image_source, bytes):
        img = Image.open(io.BytesIO(image_source)).convert("RGB")
    else:
        img = image_source.convert("RGB")
    return img


def classify_tf(image_source):
    if not HAS_TF:
        return {"error": "TensorFlow not installed. Install with: pip install tensorflow"}
    img = load_image(image_source)
    model = MobileNetV2(weights="imagenet")
    img = img.resize((224, 224))
    img_array = np.array(img, dtype=np.float32)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    preds = model.predict(img_array, verbose=0)
    decoded = decode_predictions(preds, top=3)[0]
    results = [{"label": label, "description": desc, "probability": float(prob)} for (label, desc, prob) in decoded]
    return {"engine": "tensorflow", "predictions": results}


def classify_torch(image_source):
    if not HAS_TORCH:
        return {"error": "PyTorch not installed. Install with: pip install torch torchvision"}
    img = load_image(image_source)
    weights = MobileNet_V2_Weights.IMAGENET1K_V1
    model = models.mobilenet_v2(weights=weights)
    model.eval()
    preprocess = weights.transforms()
    img_tensor = preprocess(img).unsqueeze(0)
    with torch.no_grad():
        output = model(img_tensor)
    probabilities = torch.nn.functional.softmax(output[0], dim=0)
    top_probs, top_idxs = torch.topk(probabilities, 3)
    labels_path = Path(__file__).parent.parent / "imagenet_classes.json"
    if labels_path.exists():
        with open(labels_path) as f:
            labels = json.load(f)
    results = []
    for prob, idx in zip(top_probs, top_idxs):
        i = idx.item()
        desc = labels[i] if (isinstance(labels, list) and i < len(labels)) else str(i)
        results.append({"label": str(i), "description": desc, "probability": float(prob)})
    return {"engine": "pytorch", "predictions": results}


def classify(image_source, engine="auto"):
    if engine == "auto":
        if HAS_TF:
            return classify_tf(image_source)
        elif HAS_TORCH:
            return classify_torch(image_source)
        else:
            return {"error": "No ML framework available. Install tensorflow or torch+torchvision"}
    elif engine == "tensorflow":
        return classify_tf(image_source)
    elif engine == "pytorch":
        return classify_torch(image_source)
    else:
        return {"error": f"Unknown engine: {engine}"}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m tools.image_classifier <image_path>")
        sys.exit(1)
    image_path = sys.argv[1]
    result = classify(image_path)
    print(json.dumps(result, indent=2))
