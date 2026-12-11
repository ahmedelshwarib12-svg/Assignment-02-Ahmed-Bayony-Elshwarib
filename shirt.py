import sys
import os
from PIL import Image, ImageOps


def main():
    # Check the number of command-line arguments
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_name = sys.argv[1]
    output_name = sys.argv[2]

    valid_extensions = (".jpg", ".jpeg", ".png")

    # Check that both files have valid extensions
    input_ext = os.path.splitext(input_name)[1].lower()
    output_ext = os.path.splitext(output_name)[1].lower()

    if input_ext not in valid_extensions or output_ext not in valid_extensions:
        sys.exit("Invalid output")

    # Check that the extensions match
    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    # Open the input image and the shirt
    try:
        photo = Image.open(input_name)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")

    # Resize and crop the photo to the shirt's size
    photo = ImageOps.fit(photo, shirt.size)

    # Overlay the shirt, using it as its own mask
    photo.paste(shirt, shirt)

    # Save the result
    photo.save(output_name)


if __name__ == "__main__":
    main()
