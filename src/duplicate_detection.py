
"""
Industrial Annotation Lab

Module: Duplicate Detection
Version: 0.1.0

Purpose:
Identify exact duplicate image files using SHA-256.
"""

from pathlib import Path
from collections import defaultdict
from pprint import pprint

from image_discovery import discover_images
from image_metadata import calculate_file_hash


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def detect_exact_duplicates(
    image_paths: list[Path]
) -> dict:
    """
    Identify exact duplicate files using SHA-256.

    Args:
        image_paths: List of discovered image paths.

    Returns:
        dict: Duplicate detection results.
    """

    hash_groups = defaultdict(list)

    failed_images = []

    for image_path in image_paths:

        try:

            file_hash = calculate_file_hash(image_path)

            hash_groups[file_hash].append(image_path)

        except (OSError, ValueError) as error:

            failed_images.append({
                "file_name": image_path.name,
                "error": str(error)
            })

    duplicate_groups = {
        file_hash: paths
        for file_hash, paths in hash_groups.items()
        if len(paths) > 1
    }

    total_images = len(image_paths)

    processed_images = sum(
        len(paths) for paths in hash_groups.values()
    )

    unique_images = len(hash_groups)

    duplicate_images = processed_images - unique_images

    duplicate_rate = (
        duplicate_images / processed_images * 100
        if processed_images > 0
        else None
    )

    results = {
        "total_images": total_images,
        "processed_images": processed_images,
        "failed_images_count": len(failed_images),
        "unique_images": unique_images,
        "duplicate_images": duplicate_images,
        "duplicate_group_count": len(duplicate_groups),
        "duplicate_rate": round(duplicate_rate, 4)
        if duplicate_rate is not None
        else None,
        "duplicate_groups": duplicate_groups,
        "failed_images": failed_images
    }

    return results


if __name__ == "__main__":

    raw_directory = PROJECT_ROOT / "data" / "raw"
    images = discover_images(raw_directory)
    results = detect_exact_duplicates(images)
    print("=" * 60)
    print("INDUSTRIAL ANNOTATION LAB")
    print("EXACT DUPLICATE DETECTION")
    print("=" * 60)

    print("\nDUPLICATE DETECTION SUMMARY\n")

    summary = {
        key: value
        for key, value in results.items()
        if key not in (
            "duplicate_groups",
            "failed_images"
        )
    }
    pprint(summary, sort_dicts=False)
    print("\nDUPLICATE IMAGE GROUPS\n")
    if not results["duplicate_groups"]:
        print("No exact duplicate images found.")

    else:

        for index, (file_hash, paths) in enumerate(
            results["duplicate_groups"].items(),
            start=1
        ):

            print(f"\nDuplicate Group {index}")
            print(f"SHA-256: {file_hash}")

            for path in paths:

                print(f"  - {path.name}")

    if results["failed_images"]:
        print("\nFAILED IMAGES\n")
        pprint(results["failed_images"])
    print("\nDuplicate detection completed.")
