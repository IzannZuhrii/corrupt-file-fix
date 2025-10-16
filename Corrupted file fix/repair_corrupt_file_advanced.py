import os

def try_all_jpeg_headers(input_file):
    with open(input_file, 'rb') as f:
        original_data = f.read()
    
    headers = [
        ('jfif', b'\xff\xd8\xff\xe0'),
        ('exif', b'\xff\xd8\xff\xe1'), 
        ('plain', b'\xff\xd8\xff\xdb'),
        ('jfif2', b'\xff\xd8\xff\xe0\x00\x10\x4a\x46\x49\x46\x00\x01'),
    ]
    
    for name, header in headers:
        output_file = f'repaired_{name}.jpg'
        # Sesuaikan panjang header yang diganti
        repaired_data = header + original_data[len(header):]
        with open(output_file, 'wb') as f:
            f.write(repaired_data)
        print(f"Created: {output_file} with header {name}")

try_all_jpeg_headers('file.jpg')
