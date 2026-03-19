# Fraud Detection using Machine Learning

## Overview
This project builds a fraud detection model using Python and scikit-learn on the Credit Card Fraud dataset. The goal is to identify fraudulent transactions while handling severe class imbalance.

## Dataset
- Source: Credit Card Fraud Detection dataset
- Rows: 284,807
- Columns: 31
- Fraud cases: 492

## Tools Used
- Python
- pandas
- scikit-learn
- matplotlib

## Project Steps
1. Loaded and explored the dataset
2. Analyzed class imbalance
3. Trained a baseline Logistic Regression model
4. Improved the model using feature scaling
5. Compared fraud precision, recall, and ROC-AUC

## Results

### Baseline Logistic Regression
- ROC-AUC: 0.953
- Fraud Precision: 0.87
- Fraud Recall: 0.72
- Fraud F1-score: 0.79

### Scaled Logistic Regression
- ROC-AUC: 0.961
- Fraud Precision: 0.83
- Fraud Recall: 0.63
- Fraud F1-score: 0.72

## Key Insight
The scaled model improved ROC-AUC, but the baseline model detected a higher percentage of fraud cases. This shows the tradeoff between overall model performance and fraud recall in imbalanced datasets.

## Future Improvements
- Try Random Forest and XGBoost
- Tune decision threshold
- Apply SMOTE or other balancing methods
- Build a dashboard

## How to Run
1. Install dependencies
2. Put `creditcard.csv` inside the `data` folder
3. Run the Python files in the `src` folder
