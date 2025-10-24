from PIL import Image
import os
import argparse

def gif_to_images(path):
    gif = Image.open(path)
    frame_num = 0

    try:
        while True:
            gif.seek(frame_num)
            gif.save(f'{os.path.splitext(path)[0]}-{frame_num}.png')
            frame_num += 1
    except EOFError:
        pass

    print(f"Extracted {frame_num} frames")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Extract frames from a GIF file.')
    parser.add_argument('path', type=str, help='Path to the GIF file')
    args = parser.parse_args()
    gif_to_images(args.path)

# Example usage:
# gif_to_images('figs/intro.gif')
# From the command line, run:
# python gif2image.py intro.gif