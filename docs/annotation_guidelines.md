# Industrial Annotation Lab — Annotation Guidelines

## 1. Introduction

This document establishes standardized annotation guidelines for industrial image annotation, component feature identification and manufacturing defect detection.

## 2. Objectives

- Establish consistent annotation classes.
- Standardize annotation procedures.
- Reduce labeling errors and ambiguity.
- Maintain annotation accuracy and completeness.
- Support CTQ-driven industrial inspection.
- Enable annotation automation and quality validation.

## 3. Annotation Class Definitions

| Class ID | Class Name | Category | Preferred Annotation |
|---|---|---|---|
| 0 | scratch | Surface defect | Polygon or segmentation |
| 1 | dent | Surface defect | Polygon or segmentation |
| 2 | crack | Surface defect | Polygon or segmentation |
| 3 | surface_porosity | Surface defect | Instance segmentation |
| 4 | surface_pitting | Surface defect | Segmentation |
| 5 | surface_finish_defect | Surface defect | Polygon or segmentation |
| 6 | burr | Edge defect | Polygon or contour |
| 7 | casting_flash | Edge defect | Polygon or segmentation |
| 8 | edge_chip | Edge defect | Polygon or segmentation |
| 9 | edge_deformation | Geometric defect | Contour |
| 10 | flange_deformation | Geometric defect | Contour |
| 11 | wall_deformation | Geometric defect | Contour |
| 12 | damaged_slot | Functional defect | Polygon |
| 13 | blocked_hole | Functional defect | Segmentation |
| 14 | foreign_material | Surface defect | Segmentation |
| 15 | corrosion | Surface defect | Segmentation |
| 16 | through_hole | Component feature | Bounding box or contour |
| 17 | mounting_slot | Component feature | Bounding box or polygon |

## 4. General Annotation Rules

- Annotate only visible and identifiable features.
- Select the most appropriate annotation class.
- Follow the defined coordinate system.
- Ensure annotation geometry remains within image boundaries.
- Avoid unnecessary background inclusion.
- Avoid duplicate annotations of the same instance.
- Maintain consistent labeling across similar images.
- Preserve original image dimensions and coordinate references.
- Flag uncertain annotations for human review.

## 5. Bounding Box Guidelines

- Enclose the entire visible target region.
- Minimize unnecessary background inclusion.
- Maintain valid minimum and maximum coordinates.
- Ensure positive bounding box width and height.
- Annotate separate object instances independently.

## 6. Polygon Guidelines

- Follow the visible object or defect boundary.
- Use sufficient points to represent irregular geometry.
- Avoid unnecessary vertices.
- Ensure polygons contain at least three distinct points.
- Avoid self-intersecting polygons.

## 7. Segmentation Guidelines

- Assign labels to the visible target pixels.
- Preserve defect boundaries as accurately as possible.
- Distinguish separate instances where required.
- Avoid assigning background pixels to defect classes.
- Document uncertain or ambiguous boundaries.

## 8. Keypoint and Contour Guidelines

- Identify consistent geometric reference points.
- Preserve point ordering where required.
- Maintain visibility attributes for keypoints.
- Follow the actual visible component boundary.
- Do not estimate hidden geometry as observed geometry.

## 9. Industrial Defect Guidelines

Intentional manufacturing features must not be classified as defects.

Examples include:

- Designed grooves
- Normal machining marks
- Mounting holes
- Mounting slots
- Structural ribs
- Acceptable casting texture

Reflections, shadows and illumination artifacts must not be annotated as physical defects.

Visually ambiguous conditions must be flagged for review rather than assigned an unsupported class.

## 10. Negative Samples

Images containing no visible target defects are valuable for model development.

Negative images must be reviewed to ensure annotation completeness before being accepted into the dataset.

A negative image does not independently establish that a component satisfies every industrial quality requirement.

## 11. Annotation Review Status

Supported review states:

- draft
- pending_review
- approved
- rejected
- needs_correction

Automated and AI-assisted annotations must be reviewed before acceptance as ground-truth annotations.

## 12. Industrial Measurement Limitations

Annotation identifies and localizes visible features and defects.

Physical measurements require validated spatial calibration or suitable measurement sensors.

Defect depth and hidden component geometry cannot be determined reliably from ordinary two-dimensional annotations alone.

Product acceptance decisions must follow authorized customer specifications.

## 13. Data Confidentiality

Confidential industrial images, customer-specific annotations, proprietary defect definitions and inspection tolerances must remain in authorized storage environments.

## 14. Document Status

Version: 0.1.0

Status: Proposed initial annotation guidelines.

Annotation classes, definitions and labeling rules will be refined through research, experimentation, human review and validated industrial inspection requirements.