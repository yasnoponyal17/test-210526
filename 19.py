from PIL import Image

def create_image(width=300, height=100, filename="image.png"):
    image = Image.new('RGB', (width, height), color='white')
    image.save(filename)

if __name__ == "__main__":
    create_image()