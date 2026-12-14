# Basic Text Recognition (OCR) with a Pre-Trained Model

A basic text recognition project built in Python as part of my AI internship at **DecodeLabs**. It reads the text inside an image using a pre-trained OCR engine and displays what it found, with a confidence score for every word.

## Goal

Implement a basic image or text recognition task using available libraries:
- Use a pre-trained model or simple library
- Perform recognition on sample input
- Display the output clearly

## How It Works

1. **Input:** the script uses an image you give it, or creates a sample image with text if you don't give one.
2. **Recognition:** the image is converted to grayscale and passed to **Tesseract**, a pre-trained OCR (Optical Character Recognition) engine, through the `pytesseract` library.
3. **Output:** the script prints
   - the full recognized text
   - every word with a **confidence score** (0 to 100%)
   - the number of words found and the average confidence
4. **Visual result:** it saves `recognition_result.png`, the same image with a box around each recognized word. Green means 80% or more confident, orange means 50 to 79%, and red means below 50%.

## Sample Output

Input image (`sample_input.png`) and the result with recognition boxes:

![Recognition result](recognition_result.png)

```
RECOGNIZED TEXT
DecodeLabs Al Internship
Project 4: Text Recognition

Hello World 2026

Word                  Confidence
--------------------------------
DecodeLabs                 92.0%
Al                         88.0%
Internship                 96.0%
Project                    96.0%
4:                         95.0%
Text                       95.0%
Recognition                96.0%
Hello                      96.0%
World                      96.0%
2026                       95.0%
--------------------------------
Words found       : 10
Average confidence: 94.5%
```

## Understanding the Model Output

- **Confidence** shows how sure the model is about each word. High scores (90%+) mean the text was clear.
- The model read "AI" as **"Al"** (capital I looks like a lowercase L in this font). It gave this word a lower score (88%) than most others, which shows that confidence scores can hint at where mistakes may be.
- When I tested a rotated, blurry, noisy version of the same image, the average confidence dropped to about **59%** and several words were misread. This shows that OCR results depend a lot on image quality.

Exact results can differ slightly between computers because fonts differ.

## Requirements

- Python 3.8 or higher
- Python libraries: `pytesseract` and `pillow`
- The **Tesseract OCR** program itself (it is separate from Python)

### Installation

```bash
pip install pytesseract pillow
```

Then install Tesseract:
- **Windows:** download the installer from [UB Mannheim's Tesseract page](https://github.com/UB-Mannheim/tesseract/wiki) and install it with the default settings. The script finds it automatically at `C:\Program Files\Tesseract-OCR\`.
- **Mac:** `brew install tesseract`
- **Linux:** `sudo apt install tesseract-ocr`

## How to Run

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd YOUR-REPO-NAME
python text_recognition.py                  # uses the built-in sample image
python text_recognition.py my_picture.png   # uses your own image
```

## Project Structure

```
├── text_recognition.py       # the full program
├── sample_input.png          # sample input image
├── recognition_result.png    # output with recognition boxes
└── README.md
```

## Skills Practiced

- Using AI libraries (`pytesseract`, `Pillow`)
- Understanding model outputs (recognized text, confidence scores, bounding boxes)
- Basic image handling and preprocessing
- Handling errors (missing file, missing Tesseract)

## Limitations and Future Improvements

- Works best on clear, printed text. Handwriting, blur and tilted images reduce accuracy.
- Add preprocessing (thresholding, deskewing) with OpenCV to improve results on poor images.
- Try a deep learning OCR library such as EasyOCR and compare results.
- Extend the project to image classification with a pre-trained model such as MobileNet.

## Author

Sarah Moazzam
AI Intern at DecodeLabs
[LinkedIn](www.linkedin.com/in/sarah-moazzam-04a953406) · [GitHub](https://github.com/Sarahcodes22)
