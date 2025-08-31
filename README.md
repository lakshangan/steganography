Steganography CLI Tool
======================

A Python command-line tool to hide secret messages inside images and retrieve them. Uses LSB (Least Significant Bit) steganography for invisible encoding.

Features
--------

- Encode secret messages into images (PNG recommended).  
- Decode hidden messages from stego images.  
- End-to-end encoding without creating intermediate text files.  
- Simple command-line interface.  

Requirements
------------

- Python 3.6+
- Pillow library (Python Imaging Library)

Installation
------------

1. Clone the repository:

   cd /your/desired/path
   git clone https://github.com/lakshangan/steganography.git
   cd steganography

2. Install dependencies:

   python3 -m pip install --upgrade pip
   python3 -m pip install pillow

Usage
-----

Run the CLI tool:

   python3 stego.py

You will see:

   Stego CLI Tool
   Do you want to Encode (E) or Decode (D)?

Encoding a message
-----------------

1. Choose `E` for encode.  
2. Enter the path to your cover image:

   Enter path to cover image: cover_image.png

3. Enter your secret message:

   Enter your secret message: Hello World!

4. Enter the output stego image filename:

   Enter output stego image name: secret_image.png

Your message will be hidden inside `secret_image.png`.

Decoding a message
-----------------

1. Choose `D` for decode.  
2. Enter the path to the stego image:

   Enter path to stego image: secret_image.png

3. Extracted secret message will be printed:

   🔍 Extracted secret message: Hello World!

How It Works
------------

- Each character is converted into 8-bit binary.  
- Bits are stored in the least significant bit (LSB) of the red channel of the image pixels.  
- The message ends with a delimiter "%%", which marks the end during decoding.  

Notes
-----

- Image quality: Stego image visually looks the same as the original.  
- Message length: Ensure the image has enough pixels; 1 character = 8 pixels.  
- File types: PNG is recommended. JPEG compression may cause decoding errors.  

Future Improvements
-------------------

- Password-protected encrypted messages.  
- Use all RGB channels for faster encoding of longer messages.  
- Create a web interface for easy usage.  

License
-------

Open-source and free to use.

Author
------

Lakshan Ganesan  
GitHub: https://github.com/lakshangan
