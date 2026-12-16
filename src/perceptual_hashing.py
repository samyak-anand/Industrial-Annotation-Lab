
"""
Industrial Annotation Lab

Module: Perceptual Hashing
Version: 0.1.0

Purpose:
Generate visual image hashes for similarity analysis.
"""

from pathlib import Path
from pprint import pprint

import cv2
import numpy as np

from image_discovery import discover_images


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def calculate_average_hash(
    image_path: str | Path,
    hash_size: int = 8
) -> str:
    """
    Calculate the Average Hash (aHash) of an image.

    Args:
        image_path: Path to the image file.
        hash_size: Width and height of the hash matrix.

    Returns:
        str: Binary perceptual hash.
    """

    path = Path(image_path).resolve()

    if not path.is_file():
        raise FileNotFoundError(
            f"Image file not found: {path}"
        )

    if hash_size <= 0:
        raise ValueError(
            "Hash size must be greater than zero."
        )

    # Step 1: Load image in grayscale
    image = cv2.imread(
        str(path),
        cv2.IMREAD_GRAYSCALE
        | cv2.IMREAD_IGNORE_ORIENTATION
    )

    if image is None:
        raise ValueError(
            f"Unable to decode image: {path.name}"
        )

    # Step 2: Resize image
    resized_image = cv2.resize(
        image,
        (hash_size, hash_size),
        interpolation=cv2.INTER_AREA
    )

    # Step 3: Calculate mean intensity
    average_intensity = np.mean(resized_image)

    # Step 4: Generate binary matrix
    binary_matrix = resized_image > average_intensity

    # Step 5: Flatten binary matrix
    flattened_hash = binary_matrix.flatten()

    # Step 6: Convert Boolean values into binary string
    image_hash = "".join(
        "1" if value else "0"
        for value in flattened_hash
    )

    return image_hash


if __name__ == "__main__":

    raw_directory = PROJECT_ROOT / "data" / "raw"

    images = discover_images(raw_directory)

    print("=" * 60)
    print("INDUSTRIAL ANNOTATION LAB")
    print("PERCEPTUAL HASHING")
    print("=" * 60)

    if not images:
        print("No supported images found.")
        raise SystemExit(0)

    sample_image = images[0]

    average_hash = calculate_average_hash(sample_image)

    metadata = {
        "file_name": sample_image.name,
        "hash_algorithm": "aHash",
        "hash_size": 8,
        "hash_length": len(average_hash),
        "perceptual_hash": average_hash,
        "hash_valid": (
            len(average_hash) == 64
            and set(average_hash).issubset({"0", "1"})
        )
    }

    print("\nAVERAGE HASH RESULTS\n")

    pprint(metadata, sort_dicts=False)

    print("\nHASH MATRIX\n")

    for index in range(0, len(average_hash), 8):

        print(
            " ".join(
                average_hash[index:index + 8]
            )
        )

    print("\nPerceptual hashing completed.")
