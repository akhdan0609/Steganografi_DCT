import cv2
import numpy as np

IMAGE_PATH = r"C:\Users\akhda\Documents\Tugas UAS pengelolahan citra Digital\ti_unusia.jpg"
BLOCK_SIZE = 8
END_MARKER = "###"

img = cv2.imread(IMAGE_PATH, cv2.IMREAD_GRAYSCALE)
if img is None:
    raise ValueError("Gambar tidak ditemukan")

img = img.astype(np.float32)
h, w = img.shape

bits = []

for y in range(0, h - BLOCK_SIZE + 1, BLOCK_SIZE):
    for x in range(0, w - BLOCK_SIZE + 1, BLOCK_SIZE):
        block = img[y:y+8, x:x+8] - 128
        dct_block = cv2.dct(block)

        coef = dct_block[4, 4]
        bits.append("1" if coef > 0 else "0")

binary = "".join(bits)

message = ""
for i in range(0, len(binary), 8):
    byte = binary[i:i+8] 
    if len(byte) < 8:
        break
    char = chr(int(byte, 2))
    message += char
    if message.endswith(END_MARKER):
        break

print("Pesan tersembunyi:")
print(message.replace(END_MARKER, ""))