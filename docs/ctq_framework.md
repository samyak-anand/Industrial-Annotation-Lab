# Industrial Annotation Lab — CTQ Framework

## 1. Introduction

Critical-to-Quality (CTQ) parameters represent measurable or verifiable product characteristics that are important for satisfying customer requirements and manufacturing quality objectives.

The Industrial Annotation Lab uses CTQ parameters to establish annotation requirements, defect categories, component features, inspection regions and validation methodologies.

## 2. Objectives

- Identify important industrial quality characteristics.
- Establish relationships between CTQ parameters and annotation techniques.
- Define component feature and defect categories.
- Support industrial inspection requirements.
- Establish traceability between quality requirements and annotations.
- Distinguish annotation from physical measurement and quality decisions.

## 3. CTQ Classification

### 3.1 Dimensional and Geometric Quality

- Thickness
- Width
- Diameter
- Radius
- Chamfer
- Straightness
- Circularity
- Flatness
- Gaps and steps
- Edge alignment

### 3.2 Surface Quality

- Scratches
- Dents
- Cracks
- Surface porosity
- Surface pitting
- Surface finish defects
- Corrosion
- Coating irregularities
- Foreign material

### 3.3 Edge Quality

- Burrs
- Casting flash
- Edge chips
- Edge cracks
- Edge deformation
- Edge roughness

### 3.4 Component Feature Quality

- Mounting holes
- Mounting slots
- Structural ribs
- Feature presence
- Missing features
- Blocked holes
- Damaged slots
- Feature deformation

## 4. CTQ and Annotation Mapping

| CTQ Parameter | Proposed Annotation Technique |
|---|---|
| Thickness | Keypoints and contours |
| Width | Contours and keypoints |
| Diameter | Contours |
| Circularity | Contours |
| Alignment | Keypoints |
| Scratch | Polygon or segmentation |
| Dent | Segmentation |
| Crack | Polygon or segmentation |
| Burr | Polygon or contour |
| Casting flash | Polygon or segmentation |
| Edge chip | Polygon or segmentation |
| Surface porosity | Instance segmentation |
| Mounting hole | Bounding box or contour |
| Blocked hole | Bounding box or segmentation |
| Damaged slot | Polygon or contour |

## 5. CTQ Attributes

Each CTQ definition may contain the following attributes:

- CTQ identifier
- CTQ name
- CTQ category
- Component type
- Inspection region
- Inspection objective
- Associated annotation classes
- Annotation technique
- Measurement method
- Measurement unit
- Nominal value
- Lower specification limit
- Upper specification limit
- Acceptance criteria
- Requirement source
- Requirement version
- Validation status

## 6. CTQ-Driven Annotation Workflow

1. Identify product quality requirements.
2. Establish CTQ parameters.
3. Define inspection regions.
4. Establish annotation classes.
5. Select appropriate annotation techniques.
6. Generate candidate annotations.
7. Validate annotation quality.
8. Perform calibrated measurements where required.
9. Evaluate results against approved acceptance criteria.

## 7. Measurement and Annotation Separation

Image annotation identifies, classifies and localizes visible component features and defects.

Physical dimensional measurements require validated calibration, suitable imaging geometry or appropriate measurement sensors.

Two-dimensional image annotations cannot independently establish physical defect depth or hidden component geometry.

## 8. Acceptance Criteria

Customer-specific tolerances must not be assumed or invented.

Nominal values, specification limits and acceptance criteria must be obtained from authorized and validated industrial requirements.

Unknown tolerances must remain undefined until confirmed.

## 9. Data Confidentiality

Customer specifications, proprietary tolerances, engineering drawings and confidential inspection requirements must remain in authorized storage environments.

## 10. Document Status

Version: 0.1.0

Status: Proposed initial CTQ framework.

The CTQ categories and annotation mappings will be refined throughout research, experimentation and implementation.