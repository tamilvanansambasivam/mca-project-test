---
# MULTI-MODAL SENSING IN COLONOSCOPY

# A DATA-DRIVEN SIMULATION APPROACH
---

# ABSTRACT

This project addresses the problem of estimating physical states such as contact force, curvature, and orientation from coupled optical sensor signals. In soft sensing systems, multiple physical variables influence the same signals simultaneously, making independent estimation difficult.

To study this problem, a simulation-based multi-modal sensing framework was developed. Synthetic optical signals were generated using nonlinear equations influenced by force, curvature, and orientation. A cascaded machine learning architecture was implemented in which force is estimated first and then used to improve curvature and orientation estimation.

The system was evaluated using Random Forest models. Performance was measured using Root Mean Square Error (RMSE) for regression tasks and classification accuracy for orientation prediction. Results show that the cascaded approach improves stability and reduces interference between variables compared to direct prediction models.

---

# ACKNOWLEDGEMENT

I sincerely thank my project guide and faculty members for their continuous support and guidance throughout this project. I also thank my institution for providing the necessary resources to complete this work successfully.

---

# CHAPTER 1

# INTRODUCTION

## 1.1 Introduction

Colonoscopy is a medical procedure used to inspect the colon using a flexible instrument. During navigation, the instrument bends and makes contact with tissue. Monitoring applied force and device curvature is important to prevent injury and ensure accurate positioning.

Soft optical sensors detect deformation through changes in light transmission. However, these sensors respond to multiple physical factors simultaneously. Both force and curvature influence the same optical signals. This creates signal coupling.

Signal coupling makes it difficult to determine which physical variable caused a signal change. This project focuses on solving that estimation problem using machine learning.

---

## 1.2 Problem Statement

The core problem is:

> Multiple optical signals are influenced simultaneously by force and curvature, making it difficult to estimate these physical states independently.

Because the same signal may increase due to either force or bending, direct estimation methods may produce inaccurate results. A structured approach is required to separate these effects.

---

## 1.3 Objectives of the Project

The objectives are:

1. To simulate nonlinear multi-modal optical sensor signals.
2. To generate a synthetic dataset representing coupled behavior.
3. To design and implement a cascaded machine learning architecture.
4. To compare cascaded and direct estimation models.
5. To evaluate system performance using quantitative metrics.
6. To develop a demonstration interface.

---

## 1.4 Scope of the Project

This project is simulation-based and software-focused. It includes:

- Synthetic sensor modeling.
- Machine learning implementation.
- Performance evaluation.

It does not include hardware fabrication or medical deployment.

---

## 1.5 Organization of the Report

Chapter 1 introduces the project.
Chapter 2 reviews literature.
Chapter 3 analyzes system requirements.
Chapter 4 describes system design.
Chapter 5 explains implementation.
Chapter 6 presents results.
Chapter 7 concludes the project.

---

# CHAPTER 2

# LITERATURE SURVEY

## 2.1 Introduction

Soft sensing systems are widely studied in robotics and medical devices. Optical waveguide sensors are flexible and sensitive to deformation. Machine learning methods are used to interpret complex sensor responses.

---

## 2.2 Review of Existing Systems

Traditional systems use polynomial fitting models. These assume fixed mathematical relationships between deformation and signal output.

Recent systems apply machine learning to handle nonlinear behavior. Some use cascaded architectures to improve estimation reliability.

---

## 2.3 Limitations of Existing Systems

Limitations include:

- Signal interference between force and curvature.
- Sensitivity to noise.
- Complex calibration procedures.
- Hardware dependency.

---

## 2.4 Proposed System Overview

The proposed system simulates multi-modal optical sensing and applies cascaded machine learning for state estimation. The architecture is structured to reduce variable interference.

---

# CHAPTER 3

# SYSTEM ANALYSIS

## 3.1 Existing System

Existing systems use analytical models or direct regression. These methods estimate physical states directly from sensor signals. However, because signals are coupled, estimation accuracy may decrease.

---

## 3.2 Proposed System

The proposed system introduces:

- Synthetic data modeling.
- Cascaded machine learning.
- Structured state estimation.

Force is estimated first. The predicted force is then used to improve curvature and orientation estimation.

---

## 3.3 System Requirements

### Functional Requirements

- Generate synthetic sensor data.
- Train machine learning models.
- Predict force, curvature, and orientation.
- Display results through an interface.

### Non-Functional Requirements

- Accuracy.
- Stability under noise.
- Scalability.
- Ease of use.

---

# CHAPTER 4

# SYSTEM DESIGN

## 4.1 System Architecture

The system consists of:

1. Data Generation Module.
2. Model Training Module.
3. Cascaded Estimation Module.
4. Evaluation Module.
5. Visualization Interface.

Data flows from synthetic generation to prediction and evaluation.

---

## 4.2 Data Flow Diagram (Description)

Input: Physical variables (Force, Curvature, Orientation).
Processing: Signal generation → ML models → Cascaded estimation.
Output: Predicted states and performance metrics.

---

## 4.3 UML Diagrams (Description)

### Use Case Diagram

User generates data, trains model, and views predictions.

### Class Diagram

Classes include:

- DataGenerator
- ForceModel
- CurvatureModel
- OrientationModel
- Dashboard

---

# CHAPTER 5

# IMPLEMENTATION

## 5.1 Tools and Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Streamlit

---

## 5.2 Module Description

### Data Generation Module

Generates 50,000 samples using nonlinear equations with noise.

### Model Training Module

Trains Random Forest models for regression and classification.

### Cascaded Estimation Module

Implements two-stage estimation: force first, then shape.

### Interface Module

Displays real-time predictions.

---

## 5.4 Screenshots

Include screenshots of:

- Dataset generation.
- Model training output.
- Streamlit interface.
- Prediction results.

---

# CHAPTER 6

# RESULTS AND DISCUSSION

## 6.1 System Testing

The dataset was divided into training and testing sets. Performance was evaluated using RMSE and accuracy.

---

## 6.2 Output Results

Example results:

Force RMSE: Low error
Curvature RMSE: Low error
Orientation Accuracy: Above 90%

Cascaded architecture demonstrated improved separation of variables compared to direct prediction.

---

# CHAPTER 7

# CONCLUSION AND FUTURE WORK

## 7.1 Conclusion

This project demonstrated that multi-modal optical sensing can be simulated and interpreted using cascaded machine learning. The structured approach improves estimation stability in coupled systems.

---

## 7.2 Future Enhancements

- Implement deep learning models.
- Introduce advanced noise modeling.
- Extend to multi-contact scenarios.
- Integrate with physical hardware in future research.

---

# REFERENCES

1. Del Bono et al., “Multi-Modal Sensing in Colonoscopy: A Data-Driven Approach,” IEEE Robotics and Automation Letters, 2026.
2. Related literature on soft robotics and machine learning-based sensing.

---
