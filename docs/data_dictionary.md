# Industrial Annotation Lab — Data Dictionary

## 1. Introduction

The data dictionary defines the data entities, attributes, data types, validation rules and relationships required by the Industrial Annotation Lab.

## 2. Objectives

- Standardize data representation.
- Establish consistent naming conventions.
- Maintain image and annotation traceability.
- Support annotation validation.
- Support CTQ-driven industrial inspection.
- Enable future database and API integration.

## 3. Data Entities

| Entity ID | Entity |
|---|---|
| E01 | Image Metadata |
| E02 | Component Metadata |
| E03 | Annotation Metadata |
| E04 | Annotation Geometry |
| E05 | Class Definition |
| E06 | CTQ Parameters |
| E07 | Validation Metadata |
| E08 | Dataset Metadata |

## 4. Entity 01 — Image Metadata

Image metadata describes the identification, technical characteristics, source and processing history of an image.

| Field | Data Type | Required | Description |
|---|---|---|---|
| image_id | UUID | Yes | Unique image identifier |
| file_name | String | Yes | Original file name |
| file_path | String | Yes | Relative local storage path |
| file_format | String | Yes | Image file format |
| width_px | Integer | Yes | Image width in pixels |
| height_px | Integer | Yes | Image height in pixels |
| channels | Integer | Yes | Number of decoded image channels |
| color_space | String | Yes | Colour representation of decoded image |
| bit_depth | Integer | Yes | Bits per channel in the decoded representation |
| file_size_bytes | Integer | Yes | Image file size in bytes |
| file_hash | String | Yes | SHA-256 file integrity hash |
| source_type | Enum | Yes | Source category |
| component_id | String | No | Associated component identifier |
| camera_id | String | No | Acquisition camera identifier |
| view_angle_deg | Float | No | Camera viewing angle under a documented convention |
| capture_timestamp | Datetime | No | Original acquisition timestamp |
| ingestion_timestamp | Datetime | Yes | System ingestion timestamp |
| calibration_id | String | No | Associated calibration reference |
| parent_image_id | UUID | No | Identifier of the source image |
| processing_status | Enum | Yes | Current image processing stage |

### 4.1 Source Type Values

- camera
- public_dataset
- synthetic
- authorized_external
- unknown

### 4.2 Processing Status Values

- raw
- processed
- failed

### 4.3 Validation Rules

- Image identifiers must be unique.
- Image dimensions must be positive integers.
- Image files must exist and be readable.
- Channel count, colour space and bit depth must agree with the decoded image representation.
- File size must be greater than zero.
- File hashes must be calculated using SHA-256.
- Missing optional metadata must be represented using null values.
- Original images must not be overwritten.
- Processed images must reference their source images.
- Physical measurements must not be inferred without appropriate calibration.
- Confidential metadata must remain in authorized local storage.

## 5. Remaining Entities

The remaining data entities will be defined incrementally during the research and development process.

## 6. Document Status

Version: 0.1.0

Status: Initial draft.

The data dictionary will be refined based on implementation requirements, experimental findings and validated industrial inspection objectives.