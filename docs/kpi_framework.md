# Industrial Annotation Lab — KPI Framework

## 1. Introduction

The KPI framework establishes measurable indicators for evaluating the accuracy, completeness, consistency, efficiency and reliability of industrial image annotation processes.

## 2. Objectives

- Measure annotation quality.
- Evaluate geometric annotation accuracy.
- Identify incorrect and missing annotations.
- Evaluate annotation consistency.
- Measure annotation efficiency.
- Compare manual, rule-based and AI-assisted annotation methods.
- Monitor dataset quality.
- Evaluate CTQ coverage.

## 3. KPI Categories

1. Annotation accuracy
2. Annotation completeness
3. Annotation consistency
4. Annotation efficiency
5. Automation performance
6. Dataset quality
7. CTQ coverage

## 4. KPI Registry

| KPI ID | KPI Name | Unit | Desired Direction |
|---|---|---|---|
| KPI-001 | Bounding box IoU | Score 0–1 | Higher |
| KPI-002 | Mask IoU | Score 0–1 | Higher |
| KPI-003 | Dice coefficient | Score 0–1 | Higher |
| KPI-004 | Precision | Score 0–1 | Higher |
| KPI-005 | Recall | Score 0–1 | Higher |
| KPI-006 | F1 score | Score 0–1 | Higher |
| KPI-007 | Annotation completeness | Percentage | Higher |
| KPI-008 | Class labeling accuracy | Percentage | Higher |
| KPI-009 | Invalid annotation rate | Percentage | Lower |
| KPI-010 | Duplicate annotation rate | Percentage | Lower |
| KPI-011 | Inter-annotator agreement | Score | Higher |
| KPI-012 | Average annotation time | Seconds per image | Lower |
| KPI-013 | Annotation throughput | Images per hour | Higher |
| KPI-014 | Human correction rate | Percentage | Lower |
| KPI-015 | Automated annotation acceptance rate | Percentage | Higher |
| KPI-016 | Automation time saving | Percentage | Higher |
| KPI-017 | Dataset integrity rate | Percentage | Higher |
| KPI-018 | CTQ coverage rate | Percentage | Higher |
| KPI-019 | Keypoint localization error | Pixels | Lower |
| KPI-020 | Contour boundary error | Pixels | Lower |

## 5. Mathematical Definitions

### 5.1 Intersection over Union

IoU = Intersection Area / Union Area

Measures spatial overlap between a candidate annotation and a reference annotation.

### 5.2 Dice Coefficient

Dice = 2 × Intersection Area / (Reference Area + Candidate Area)

Measures spatial agreement between annotated regions.

### 5.3 Precision

Precision = TP / (TP + FP)

### 5.4 Recall

Recall = TP / (TP + FN)

### 5.5 F1 Score

F1 = 2 × Precision × Recall / (Precision + Recall)

### 5.6 Annotation Completeness

Completeness = (Required instances correctly annotated / Total required reference instances) × 100

### 5.7 Class Labeling Accuracy

Class Labeling Accuracy = (Correctly classified matched instances / Total matched instances evaluated) × 100

### 5.8 Invalid Annotation Rate

Invalid Annotation Rate = (Invalid annotations / Total annotations evaluated) × 100

### 5.9 Duplicate Annotation Rate

Duplicate Annotation Rate = (Redundant duplicate annotations / Total annotations evaluated) × 100

### 5.10 Average Annotation Time

Average Annotation Time = Total annotation workflow time / Number of images annotated

### 5.11 Annotation Throughput

Annotation Throughput = Number of completed images / Total workflow time in hours

### 5.12 Human Correction Rate

Human Correction Rate = (Reviewed candidate annotations requiring correction / Total candidate annotations reviewed) × 100

### 5.13 Automated Annotation Acceptance Rate

Acceptance Rate = (Candidate annotations approved without correction / Total candidate annotations reviewed) × 100

### 5.14 Automation Time Saving

Time Saving = ((Manual workflow time - Assisted workflow time) / Manual workflow time) × 100

Assisted workflow time must include human review and correction.

### 5.15 Dataset Integrity Rate

Dataset Integrity Rate = (Dataset records passing defined integrity checks / Total dataset records evaluated) × 100

### 5.16 CTQ Coverage Rate

CTQ Coverage Rate = (Required applicable CTQs covered by validated inspection methods / Total required applicable CTQs) × 100

Annotation coverage and physical measurement coverage must also be reported separately.

### 5.17 Keypoint Localization Error

The Euclidean distance between a candidate keypoint and its corresponding reference keypoint.

### 5.18 Contour Boundary Error

The distance between candidate and reference boundaries using a documented boundary-distance metric.

### 5.19 Inter-Annotator Agreement

Agreement between independent annotators using suitable classification, geometric or segmentation metrics.

## 6. Evaluation Methodology

- Establish reviewed reference annotations.
- Define annotation matching criteria.
- Perform geometric and class validation.
- Calculate individual KPI values.
- Analyze results by annotation class and technique.
- Identify annotation errors.
- Compare manual and automated workflows on comparable datasets.
- Document findings and improvement opportunities.

## 7. KPI Configuration Attributes

Each KPI definition may include:

- KPI identifier
- KPI name
- KPI category
- Description
- Mathematical formula
- Measurement unit
- Input requirements
- Evaluation method
- Baseline value
- Target value
- Warning threshold
- Evaluation frequency
- Validation status
- KPI version

## 8. Evaluation Rules

- Define reference annotations before accuracy evaluation.
- Use consistent coordinate conventions.
- Define object matching rules and overlap thresholds.
- Document the treatment of unmatched instances.
- Handle zero-denominator conditions explicitly.
- Report class-level and aggregate metrics.
- Record sample sizes and evaluation limitations.
- Include human review time in workflow comparisons.

## 9. KPI Thresholds

Initial KPI thresholds will be established through experimentation and baseline evaluation.

Customer-specific acceptance thresholds must not be assumed.

Annotation quality thresholds must remain distinct from product quality acceptance tolerances.

## 10. Data Confidentiality

KPI reports containing confidential industrial images, customer specifications or proprietary inspection results must remain in authorized storage environments.

## 11. Document Status

Version: 0.1.0

Status: Proposed initial KPI framework.

The KPI registry, mathematical definitions, baseline values and evaluation thresholds will be refined through implementation and experimentation.