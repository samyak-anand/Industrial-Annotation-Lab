
"""
Industrial Annotation Lab

Module: Image Metadata
Version: 0.1.0

Purpose:
Extract basic filesystem metadata from discovered images.
"""

from pathlib import Path
from datetime import datetime, timezone
from pprint import pprint

from matplotlib import image

from image_discovery import discover_images
import cv2
from PIL import Image, ExifTags
import hashlib
import uuid
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parents[1]

#Function to extract basic filesystem metadata from an image
def extract_file_metadata(image_path: str | Path) -> dict:
    """
    Extract basic filesystem metadata from an image.

    Args:
        image_path: Path to the image file.

    Returns:
        dict: Extracted file metadata.
    """

    path = Path(image_path).resolve()

    if not path.exists():
        raise FileNotFoundError(
            f"Image does not exist: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Path is not a file: {path}"
        )

    relative_path = path.relative_to(PROJECT_ROOT)

    file_stats = path.stat()

    file_size_bytes = file_stats.st_size

    metadata = {
        "file_name": path.name,
        "file_stem": path.stem,
        "file_extension": path.suffix.lower(),
        "file_path": relative_path.as_posix(),
        "file_size_bytes": file_size_bytes,
        "file_size_kb": round(
            file_size_bytes / 1000, 2
        ),
        "file_size_mb": round(
            file_size_bytes / 1_000_000, 4
        ),
        "file_exists": path.exists(),
        "is_file": path.is_file(),
        "last_modified": datetime.fromtimestamp(
            file_stats.st_mtime,
            tz=timezone.utc
        ).isoformat()
    }

    return metadata

#Function to extract technical image metadata using OpenCV
def extract_image_metadata(image_path: str | Path) -> dict:
    """
    Extract technical metadata from a decoded image.

    Args:
        image_path: Path to the image file.

    Returns:
        dict: Technical image metadata.
    """

    path = Path(image_path).resolve()

    if not path.is_file():
        raise FileNotFoundError(
            f"Image file not found: {path}"
        )

    image = cv2.imread(
        str(path),
        cv2.IMREAD_UNCHANGED
    )

    if image is None:
        raise ValueError(
            f"Unable to decode image: {path.name}"
        )

    height, width = image.shape[:2]

    if image.ndim == 2:
        channels = 1
        color_space = "GRAY"

    elif image.ndim == 3:
        channels = image.shape[2]

        if channels == 3:
            color_space = "BGR"

        elif channels == 4:
            color_space = "BGRA"

        else:
            color_space = "UNKNOWN"

    else:
        raise ValueError("Unsupported image dimensions.")

    bit_depth = image.dtype.itemsize * 8

    total_pixels = width * height

    metadata = {
        "is_readable": True,
        "width_px": width,
        "height_px": height,
        "channels": channels,
        "color_space": color_space,
        "bit_depth": bit_depth,
        "dtype": str(image.dtype),
        "total_pixels": total_pixels,
        "megapixels": round(
            total_pixels / 1_000_000, 4
        ),
        "aspect_ratio": round(
            width / height, 4
        ),
        "memory_size_bytes": image.nbytes,
        "image_shape": list(image.shape)
    }

    return metadata

#Function to extract EXIF metadata from an image using Pillow
def extract_exif_metadata(image_path: str | Path) -> dict:
    """
    Extract EXIF metadata from an image using Pillow.

    Args:
        image_path: Path to the image file.
        Returns:
        dict: Extracted EXIF metadata.
    """
    path = Path(image_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(
            f"Image file not found: {path}"
        )
    with Image.open(path) as img:
        Exif_data= img.getexif()
        exif_metadata = {
            ExifTags.TAGS.get(tag, tag): value
            for tag, value in Exif_data.items()
        }
    #Extract additional camera acquisition metadata if available
    exif_ifd = Exif_data.get_ifd(34665)

    exif_metadata.update({
        ExifTags.TAGS.get(tag, tag): value
        for tag, value in exif_ifd.items()
    })

    def safe_text(value):
       return str(value) if value is not None else "N/A"

    metadata =  {
                "file_format": img.format,
                "pillow_mode": img.mode,
                "exif_available": bool(exif_metadata),
                "camera_make": safe_text(exif_metadata.get("Make")),
                "camera_model": safe_text(exif_metadata.get("Model")),
                "lens_model": safe_text(exif_metadata.get("LensModel")),
                "capture_timestamp_raw": safe_text(
                    exif_metadata.get("DateTimeOriginal")
                ),
                "exposure_time": safe_text(
                    exif_metadata.get("ExposureTime")
                ),
                "iso": safe_text(
                    exif_metadata.get("ISOSpeedRatings")
                    or exif_metadata.get("PhotographicSensitivity")
                ),
                "aperture": safe_text(exif_metadata.get("FNumber")),
                "focal_length": safe_text(
                    exif_metadata.get("FocalLength")
                ),
                "orientation": exif_metadata.get("Orientation"),
                "flash": exif_metadata.get("Flash")
            }
    return metadata

#Function to calculate file hash for integrity check
def calculate_file_hash(image_path: str | Path, 
                        algorithm: str = "sha256",
                        chunk_size: int=65536) -> str:
    
    """
    Calculate the hash of an image file using the specified algorithm.

    Args:
        image_path: Path to the image file.
        algorithm: Hashing algorithm to use (default is "sha256").

    Returns:
        str: Hexadecimal hash of the image file.
    """


    path = Path(image_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(
            f"Image file not found: {path}"
        )
    if chunk_size <= 0:
        raise ValueError("Chunk size must be a positive integer.")
    sha256_hash = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()
    
#Fucntion to generate a unique identifier for an image file
def genrate_image_uuid()-> str:
    """
    Generate a unique identifier (UUID) for an image file.

    Returns:
        str: A unique UUID string.
    """
    image_id= uuid.uuid4()
    return str(image_id)    
#Function to validate the genrated UUID
def validate_image_id(image_id: str) -> bool:
    """
    Validate whether an image identifier is a canonical UUID4.

    Args:
        image_id: Image identifier to validate.

    Returns:
        bool: True if valid, otherwise False.
    """

    try:
        parsed_uuid = uuid.UUID(image_id)

        return (
            parsed_uuid.version == 4
            and str(parsed_uuid) == image_id
        )

    except (ValueError, TypeError, AttributeError):
        return False

#Funtion to add timestamp to the metadata dictionary
def generate_ingestion_timestamp() -> str:
    """
    Generate a UTC timestamp for metadata ingestion.

    Returns:
        str: ISO 8601 formatted UTC timestamp.
    """
    return datetime.now(timezone.utc).isoformat()



def generate_lifecycle_metadata(
    source_type: str = "unknown"
) -> dict:
    """
    Generate initial lifecycle metadata for an image.

    Args:
        source_type: Image acquisition or ingestion source.

    Returns:
        dict: Initial image lifecycle metadata.
    """

    metadata = {
        "ingestion_timestamp": generate_ingestion_timestamp(),
        "source_type": source_type,
        "processing_status": "raw",
        "component_id": None,
        "camera_id": None,
        "view_angle_deg": None,
        "calibration_id": None,
        "parent_image_id": None
    }

    return metadata

if __name__ == "__main__":

    raw_directory = PROJECT_ROOT / "data" / "raw"

    images = discover_images(raw_directory)

    print("=" * 60)
    print("INDUSTRIAL ANNOTATION LAB")
    print("IMAGE METADATA EXTRACTION")
    print("=" * 60)

    print(f"\nTotal images discovered: {len(images)}")

    if not images:
        print("No supported images found.")
        raise SystemExit(0)

    """
    # Iterate through all discovered images
    for index, sample_image in enumerate(images, start=1):

        print("\n" + "=" * 60)

        print(f"Processing image: {index}/{len(images)}")
        print(f"Selected image: {sample_image.name}")
    """

    sample_image = images[0]      #checking of single image metadata extraction

    print(f"\nSelected image: {sample_image.name}")

    # Level 1: Filesystem metadata
    file_metadata = extract_file_metadata(sample_image)
    print("\nLEVEL 1: FILE METADATA\n")
    pprint(file_metadata, sort_dicts=False)

    # Level 2: Technical image metadata
    image_metadata = extract_image_metadata(sample_image)
    print("\nLEVEL 2: IMAGE METADATA\n")
    pprint(image_metadata, sort_dicts=False)
    
    #Level 3: EXIF metadata extraction
    exif_metadata = extract_exif_metadata(sample_image)
    print("\nLEVEL 3: EXIF METADATA\n")
    pprint(exif_metadata, sort_dicts=False)
    
    #Level 4: Calculate file hash/ File integrity check
    file_hash = calculate_file_hash(sample_image)
    integrity_metadata = {
        "hash_algorithm": "sha256",
        "file_hash": file_hash,
        "hash_length": len(file_hash),
        "hash_valid": len(file_hash) == 64,
        }
    print ("\nLEVEL 4: FILE INTEGRITY CHECK\n")
    pprint(integrity_metadata, sort_dicts=False)

    #Level 5: Generate unique identifier for the image
    image_id= genrate_image_uuid()
    identity_metadata = {
    "image_id": image_id,
    "id_type": "UUID",
    "id_version": 4,
    "id_valid": validate_image_id(image_id)
    }
    print("\nLEVEL 5: IMAGE UNIQUE IDENTIFIER\n")
    pprint(identity_metadata, sort_dicts=False)

    #Level 6: Generate lifecycle metadata for the image
    lifecycle_metadata = generate_lifecycle_metadata(
    source_type="authorized_external"
    )

    print("\nLEVEL 6: IMAGE LIFECYCLE METADATA\n")

    pprint(lifecycle_metadata, sort_dicts=False)
    #combine all metadata dictionaries
    combined_metadata_all = {
        **file_metadata,
        **image_metadata,
        **exif_metadata,
        **integrity_metadata,
        **identity_metadata,
        **lifecycle_metadata
    }
    print("\nCOMBINED METADATA (ALL LEVELS)\n")
    pprint(combined_metadata_all, sort_dicts=False)
