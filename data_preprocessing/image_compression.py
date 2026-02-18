import os
import cv2


IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}


def read_images(folder_path):
    images = []
    for filename in sorted(os.listdir(folder_path)):
        ext = os.path.splitext(filename)[1].lower()
        if ext in IMAGE_EXTENSIONS:
            filepath = os.path.join(folder_path, filename)
            img = cv2.imread(filepath)
            if img is not None:
                images.append((filename, img))
    return images


def compress_images(folder_path, output_folder=None, target_size_kb=1024, quality=85):
    if output_folder is None:
        output_folder = os.path.join(os.path.dirname(folder_path), "compressed")
    os.makedirs(output_folder, exist_ok=True)

    images = read_images(folder_path)
    results = []

    for filename, img in images:
        output_name = os.path.splitext(filename)[0] + ".jpg"
        output_path = os.path.join(output_folder, output_name)

        compressed = img.copy()
        current_quality = quality

        while True:
            cv2.imwrite(output_path, compressed, [cv2.IMWRITE_JPEG_QUALITY, current_quality])
            size_kb = os.path.getsize(output_path) / 1024

            if size_kb <= target_size_kb or current_quality <= 10:
                break

            if size_kb > target_size_kb * 2:
                scale = 0.8
                h, w = compressed.shape[:2]
                compressed = cv2.resize(compressed, (int(w * scale), int(h * scale)))
            else:
                current_quality -= 5

        original_size = os.path.getsize(os.path.join(folder_path, filename))
        compressed_size = os.path.getsize(output_path)
        ratio = (1 - compressed_size / original_size) * 100

        results.append({
            "filename": filename,
            "original_size_mb": round(original_size / (1024 * 1024), 2),
            "compressed_size_mb": round(compressed_size / (1024 * 1024), 2),
            "reduction_percent": round(ratio, 1),
        })
        print(f"{filename}: {results[-1]['original_size_mb']}MB -> {results[-1]['compressed_size_mb']}MB ({results[-1]['reduction_percent']}% smaller)")

    return results


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(__file__))
    input_folder = os.path.join(os.path.dirname(__file__), "khmer bank note")
    output_folder = os.path.join(base_dir, "dataset")
    compress_images(input_folder, output_folder)
