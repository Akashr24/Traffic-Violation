import easyocr
import re

reader = easyocr.Reader(['en'])

def extract_plate(image_path):
    result = reader.readtext(image_path)
    text = ""

    for detection in result:
        text += detection[1]

    plate = re.sub(r'[^A-Z0-9]', '', text.upper())
    return plate
