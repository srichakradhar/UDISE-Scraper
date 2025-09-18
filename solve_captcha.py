# from PIL import Image, ImageEnhance, ImageFilter, ImageOps
# import pytesseract
# import cv2

import easyocr

# Path to the image file
image_path = 'captcha.jpeg'

reader = easyocr.Reader(['en'])
result = reader.readtext(image_path)
for detection in result:
    if detection[2] > 0.5:
        print(detection[1])

exit()
# Function to preprocess the image
def preprocess_image(image_path):
    image = Image.open(image_path)
    
    # Convert to grayscale
    image = image.convert('L')
    
    # Increase contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2)
    
    # Apply a filter to reduce noise
    image = image.filter(ImageFilter.MedianFilter())
    
    # Resize the image to make characters more readable
    image = image.resize((image.width * 2, image.height * 2), Image.LANCZOS)
    
    # Invert colors to white text on black background if necessary
    image = ImageOps.invert(image)
    
    # Apply adaptive thresholding
    image = image.point(lambda p: p > 128 and 255)
    
    return image

# Preprocess the image
processed_image = preprocess_image(image_path)

# Save the processed image for verification (optional)
processed_image.save('processed_captcha.jpeg')

# Specify tesseract configuration
custom_config = r'--oem 3 --psm 8 -c tessedit_char_whitelist=0123456789abcdefghijklmnopqrstuvwxyz'

# Use pytesseract to do OCR on the processed image
text = pytesseract.image_to_string(processed_image, config=custom_config).strip()

print("The guess is", text)