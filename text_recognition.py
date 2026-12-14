"""
Basic Text Recognition (OCR) with a Pre-Trained Model
-----------------------------------------------------
Reads the text inside an image using Tesseract, a pre-trained OCR engine,
through the pytesseract library.

What this script does:
  1. Loads an image (your own file, or a sample image it creates)
  2. Runs text recognition on it
  3. Displays the recognized text clearly, with a confidence score per word
  4. Saves a copy of the image with boxes drawn around the recognized words

Run:
    python text_recognition.py                 -> uses the built-in sample image
    python text_recognition.py my_picture.png  -> uses your own image

Needs:
    pip install pytesseract pillow
    + the Tesseract program itself (see README for the Windows installer)
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont
import pytesseract
from pytesseract import Output, TesseractNotFoundError

# On Windows, Tesseract is normally installed here. If it is, use it
# automatically so you don't have to edit your PATH.
WINDOWS_TESSERACT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.name == "nt" and os.path.exists(WINDOWS_TESSERACT):
    pytesseract.pytesseract.tesseract_cmd = WINDOWS_TESSERACT

SAMPLE_FILE = "sample_input.png"
RESULT_FILE = "recognition_result.png"


# ---------------------------------------------------------------
# STEP 1: GET AN INPUT IMAGE
# ---------------------------------------------------------------
def load_font(size):
    """Try a few common fonts; fall back to Pillow's default font."""
    for name in ("arial.ttf", "Arial.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size)  # Pillow 10.1 or newer
    except TypeError:
        return ImageFont.load_default()


def create_sample_image(path):
    """Make a simple image containing text, to use as sample input."""
    image = Image.new("RGB", (950, 420), "white")
    draw = ImageDraw.Draw(image)
    font = load_font(54)
    lines = [
        "DecodeLabs AI Internship",
        "Project 4: Text Recognition",
        "Hello World 2026",
    ]
    y = 50
    for line in lines:
        draw.text((50, y), line, fill="black", font=font)
        y += 110
    image.save(path)
    return path


# ---------------------------------------------------------------
# STEP 2: RUN RECOGNITION
# ---------------------------------------------------------------
def recognize_text(image):
    """Run the pre-trained OCR model and return (full_text, list_of_words)."""
    gray = image.convert("L")  # grayscale usually helps OCR

    full_text = pytesseract.image_to_string(gray).strip()

    # image_to_data gives every word with its position and confidence (0-100)
    data = pytesseract.image_to_data(gray, output_type=Output.DICT)
    words = []
    for i, word in enumerate(data["text"]):
        confidence = float(data["conf"][i])
        if word.strip() and confidence >= 0:  # skip empty / non-text entries
            words.append({
                "text": word,
                "confidence": confidence,
                "box": (data["left"][i], data["top"][i],
                        data["width"][i], data["height"][i]),
            })
    return full_text, words


# ---------------------------------------------------------------
# STEP 3: DISPLAY THE OUTPUT CLEARLY
# ---------------------------------------------------------------
def confidence_color(confidence):
    if confidence >= 80:
        return "green"    # very sure
    if confidence >= 50:
        return "orange"   # somewhat sure
    return "red"          # unsure


def print_results(full_text, words):
    print("\n" + "=" * 55)
    print("RECOGNIZED TEXT")
    print("=" * 55)
    print(full_text if full_text else "(no text found)")

    print("\n" + "=" * 55)
    print("WORD-BY-WORD DETAILS")
    print("=" * 55)
    print(f"{'Word':<20}{'Confidence':>12}")
    print("-" * 32)
    for w in words:
        print(f"{w['text']:<20}{w['confidence']:>11.1f}%")

    if words:
        average = sum(w["confidence"] for w in words) / len(words)
        print("-" * 32)
        print(f"Words found       : {len(words)}")
        print(f"Average confidence: {average:.1f}%")


def save_annotated_image(image, words, path):
    """Draw a coloured box around each recognized word and save the picture."""
    annotated = image.convert("RGB")
    draw = ImageDraw.Draw(annotated)
    for w in words:
        x, y, width, height = w["box"]
        draw.rectangle([x, y, x + width, y + height],
                       outline=confidence_color(w["confidence"]), width=3)
    annotated.save(path)
    print(f"\nSaved annotated image to {path}")
    print("Box colours: green = 80%+ sure, orange = 50-79%, red = below 50%")


# ---------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------
def main():
    # Pick the input image
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        if not os.path.exists(image_path):
            print(f"Could not find the file: {image_path}")
            return
    else:
        image_path = create_sample_image(SAMPLE_FILE)
        print(f"No image given, so I created a sample: {image_path}")

    print(f"Reading text from: {image_path}")
    image = Image.open(image_path)

    try:
        full_text, words = recognize_text(image)
    except TesseractNotFoundError:
        print("\nTesseract is not installed (or not found).")
        print("Windows: install it from https://github.com/UB-Mannheim/tesseract/wiki")
        print("Then run this script again.")
        return

    print_results(full_text, words)
    save_annotated_image(image, words, RESULT_FILE)


if __name__ == "__main__":
    main()
