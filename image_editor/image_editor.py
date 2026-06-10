from PIL import Image, ImageEnhance, ImageFilter
import os

original_image_folder = './images'
edited_image_folder = './edited_images'

for filename in os.listdir(original_image_folder):
    original_image = Image.open(f"{original_image_folder}/{filename}")
    edited_image = original_image.filter(ImageFilter.SHARPEN)
    new_image_name = os.path.splitext(filename)[0]
    edited_image.save(f'{edited_image_folder}/{new_image_name}_edited.jpg')