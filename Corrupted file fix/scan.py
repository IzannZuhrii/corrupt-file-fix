import os

def repair_jpeg_header(input_file, output_file):
    with open(input_file, 'rb') as f:
        data = f.read()
    
    # Coba berbagai kemungkinan header
    jpeg_headers = [
        b'\xff\xd8\xff\xe0',  # JPEG JFIF
        b'\xff\xd8\xff\xe1',  # JPEG Exif
        b'\xff\xd8\xff\xdb',  # JPEG
    ]
    
    for header in jpeg_headers:
        repaired_data = header + data[4:]  # Ganti 4 byte pertama
        with open(output_file, 'wb') as f:
            f.write(repaired_data)
        print(f"Coba: {header.hex()}")

# Usage
repair_jpeg_header('file.jpg', 'repaired.jpg')
