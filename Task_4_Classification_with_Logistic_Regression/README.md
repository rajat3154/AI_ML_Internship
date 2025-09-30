# Classification with Logistic Regression

This notebook demonstrates the implementation of a Logistic Regression model for binary classification using the Breast Cancer dataset from scikit-learn.

## Table of Contents
1. [Introduction](#introduction)
2. [Dataset](#dataset)
3. [Implementation Steps](#implementation-steps)
4. [Results](#results)
5. [Visualizations](#visualizations)
6. [Key Concepts](#key-concepts)
7. [Requirements](#requirements)

## Introduction
Logistic Regression is a statistical method for analyzing datasets where the outcome variable is categorical. This notebook walks through the complete process of building and evaluating a Logistic Regression model, including data preprocessing, model training, and performance evaluation.

## Dataset
The Breast Cancer dataset from scikit-learn contains:
- 569 samples
- 30 numerical features computed from digitized images of breast masses
- Binary target variable: 0 = Malignant, 1 = Benign

## Implementation Steps
1. Import required libraries
2. Load and explore the dataset
3. Split data into training and testing sets
4. Feature scaling using StandardScaler
5. Initialize and train the Logistic Regression model
6. Generate predictions and evaluate model performance

## Results
The model achieved excellent performance metrics:
- **Accuracy**: 97%
- **Precision**: 0.98 (Malignant), 0.97 (Benign)
- **Recall**: 0.95 (Malignant), 0.99 (Benign)
- **F1-score**: 0.96 (Malignant), 0.98 (Benign)
- **ROC-AUC Score**: 0.997

## Visualizations
The notebook includes:
- ROC curve visualization showing excellent class separability
- Sigmoid function visualization demonstrating how logistic regression maps inputs to probabilities

## Key Concepts
- **Sigmoid Function**: Maps any real-valued number to a probability between 0 and 1
- **Feature Scaling**: Crucial for logistic regression to ensure features with larger numeric ranges don't dominate
- **Evaluation Metrics**: Confusion matrix, classification report, and ROC-AUC score provide comprehensive performance assessment

## Requirements
To run this notebook, you'll need:
- Python 3.x
- Jupyter Notebook
- Libraries: pandas, numpy, matplotlib, scikit-learn

The notebook demonstrates a complete machine learning workflow from data loading to model evaluation, making it a great reference for binary classification problems using logistic regression.
