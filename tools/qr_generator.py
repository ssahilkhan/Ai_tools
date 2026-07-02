import sys
import json
from pathlib import Path

try:
    import qrcode
    from qrcode.image.styledpil import StyledPilImage
    HAS_QR = True
except ImportError:
    HAS_QR = False


def generate_qr(data, output_path="qr_code.png", fill_color="black", back_color="white", box_size=10, border=4):
    if not HAS_QR:
        return {"error": "qrcode not installed. Install with: pip install qrcode[pil]"}
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(output_path)
    return {
        "data": data,
        "output_path": str(Path(output_path).absolute()),
        "size": f"{img.size[0]}x{img.size[1]}px",
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m tools.qr_generator <data> [output_path]")
        sys.exit(1)
    data = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else "qr_code.png"
    result = generate_qr(data, output)
    print(json.dumps(result, indent=2))
