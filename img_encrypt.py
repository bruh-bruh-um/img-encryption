from PIL import Image

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()
    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)
    img.save("encrypted_image.png")
    print("✅ Image encrypted and saved as encrypted_image.png")

def decrypt_image(image_path, key):
    encrypt_image(image_path, key)
    print("✅ Image decrypted and saved as encrypted_image.png")

choice = input("Encrypt or Decrypt (e/d): ")
path = input("Enter image path: ")
key = int(input("Enter numeric key (1–255): "))

if choice.lower() == 'e':
    encrypt_image(path, key)
else:
    decrypt_image(path, key)
