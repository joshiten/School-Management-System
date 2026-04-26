from django.core.exceptions import ValidationError

def validate_image_file_size(file):
    max_size_kb = 50
    if file.size > max_size_kb * 1024:
        raise ValidationError(f"Image file size must be under {max_size_kb} KB.")