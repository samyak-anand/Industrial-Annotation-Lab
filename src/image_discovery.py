
"""
Industrial Annotation Lab

Module: Image Discovery
Version: 0.1.0

Purpose:
Discover supported image files from a dataset directory.
"""

from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_supported_image_extensions() -> set[str]:
    """
    Load supported image extensions from the configuration file.

    Returns:
        set[str]: A set of supported image file extensions.
    """

    config_file = PROJECT_ROOT / "config" / "image_metadata.yaml"

    if not config_file.is_file():
        raise FileNotFoundError(
            f"Configuration file not found: {config_file}"
        )

    with config_file.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    extensions = config["image"]["supported_extensions"]

    return {ext.lower() for ext in extensions}


def discover_images(directory: str | Path) -> list[Path]:
    """
    Discover supported image files inside a directory.

    Args:
        directory: Path to the image directory.

    Returns:
        list[Path]: Sorted list of supported image paths.
    """

    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(
            f"Directory does not exist: {directory}"
        )

    if not directory.is_dir():
        raise NotADirectoryError(
            f"Invalid directory: {directory}"
        )

    supported_extensions = load_supported_image_extensions()

    images = []

    for file_path in directory.iterdir():

        if (
            file_path.is_file()
            and file_path.suffix.lower() in supported_extensions
        ):
            images.append(file_path)

    return sorted(images)


if __name__ == "__main__":

    raw_directory = PROJECT_ROOT / "data" / "raw"

    images = discover_images(raw_directory)

    print("=" * 60)
    print("INDUSTRIAL ANNOTATION LAB")
    print("IMAGE DISCOVERY")
    print("=" * 60)

    print(f"\nTotal images discovered: {len(images)}")

    print("\nAvailable images:\n")

    for index, image in enumerate(images, start=1):
        print(f"{index:03d}. {image.name}")

    print("\nImage discovery completed successfully.")



