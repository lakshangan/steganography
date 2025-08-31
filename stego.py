from PIL import Image

def encode(img_path, secret_text, output_path):
    img = Image.open(img_path)
    encoded = img.copy()
    width, height = img.size

    secret_text += "%%"  # delimiter to mark the end
    secret_bits = "".join([format(ord(c), "08b") for c in secret_text])

    index = 0
    for row in range(height):
        for col in range(width):
            if index < len(secret_bits):
                pixel = list(img.getpixel((col, row)))
                # Store 1 bit in the red channel
                pixel[0] = (pixel[0] & ~1) | int(secret_bits[index])
                encoded.putpixel((col, row), tuple(pixel))
                index += 1
            else:
                break
    encoded.save(output_path)
    print(f"✅ Secret message saved in {output_path}")

def decode(img_path):
    img = Image.open(img_path)
    width, height = img.size
    bits = []
    for row in range(height):
        for col in range(width):
            pixel = img.getpixel((col, row))
            bits.append(str(pixel[0] & 1))

    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) < 8:
            break
        char = chr(int("".join(byte), 2))
        chars.append(char)
    secret = "".join(chars).split("%%")[0]
    print("🔍 Extracted secret message:", secret)

def main():
    print("Stego CLI Tool")
    choice = input("Do you want to Encode (E) or Decode (D)? ").strip().upper()
    if choice == "E":
        img_path = input("Enter path to cover image: ").strip()
        secret_text = input("Enter your secret message: ").strip()
        output_path = input("Enter output stego image name: ").strip()
        encode(img_path, secret_text, output_path)
    elif choice == "D":
        img_path = input("Enter path to stego image: ").strip()
        decode(img_path)
    else:
        print("❌ Invalid choice. Enter E to Encode or D to Decode.")

if __name__ == "__main__":
    main()