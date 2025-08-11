import pandas as pd
import numpy as np
import os
import glob
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

def find_latest_ai_scores_file():
    # Pattern to match the AI scores files. Will be interested in the last generated file assuming that has the latest scoring (both manual as well as AI)
    pattern = "ConfusionMatrix_Pravin_with_AI_scores_*.xlsx"
    files = glob.glob(pattern)
    
    if not files:
        print("No AI scores files found.")
        return None
    
    # Sort by filename (which includes timestamp) to get the latest
    latest_file = sorted(files)[-1]
    print(f"Found latest file: {latest_file}")
    return latest_file

def clean_scores(df, manual_col, ai_col):
    # Convert manual scores to binary
    manual_scores = df[manual_col].fillna('negative').astype(str).str.lower()
    manual_binary = (manual_scores == 'positive').astype(int)
    
    # Convert AI scores to binary (unknown -> negative)
    ai_scores = df[ai_col].fillna('negative').astype(str).str.lower()
    ai_binary = (ai_scores == 'positive').astype(int)
    
    return manual_binary, ai_binary

def calculate_metrics(manual_scores, ai_scores):
    # Calculate confusion matrix with explicit labels
    cm = confusion_matrix(manual_scores, ai_scores, labels=[0, 1])
    
    # Extract values (handle cases where only one class exists)
    if cm.shape == (2, 2):
        tn, fp, fn, tp = cm.ravel()
    elif cm.shape == (1, 1):
        # Only one class exists
        if manual_scores.sum() == 0:  # All negatives
            tn, fp, fn, tp = cm[0, 0], 0, 0, 0
        else:  # All positives
            tn, fp, fn, tp = 0, 0, 0, cm[0, 0]
    else:
        # Handle other edge cases
        print(f"Warning: Unexpected confusion matrix shape: {cm.shape}")
        tn, fp, fn, tp = 0, 0, 0, 0
    
    # Calculate metrics
    accuracy = accuracy_score(manual_scores, ai_scores)
    precision = precision_score(manual_scores, ai_scores, zero_division=0)
    recall = recall_score(manual_scores, ai_scores, zero_division=0)
    f1 = f1_score(manual_scores, ai_scores, zero_division=0)
    
    # Calculate specificity
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
    
    return {
        'TP': int(tp),
        'TN': int(tn),
        'FP': int(fp),
        'FN': int(fn),
        'Accuracy': round(accuracy * 100, 2),
        'Precision': round(precision * 100, 2),
        'Recall': round(recall * 100, 2),
        'Specificity': round(specificity * 100, 2),
        'F1_Score': round(f1 * 100, 2)
    }

def create_confusion_matrix_summary():
    """
    Create confusion matrix summary for all classifiers.
    """
    # Find the latest AI scores file
    ai_file = find_latest_ai_scores_file()
    if not ai_file:
        return
    
    # Read the Excel file
    print(f"Reading file: {ai_file}")
    df = pd.read_excel(ai_file)
    print(f"Loaded {len(df)} rows")
    
    # List of classifiers to analyze
    classifiers = [
        'perihilar_infiltrate', 'pneumonia', 'bronchitis', 'interstitial', 
        'diseased_lungs', 'hypoplastic_trachea', 'cardiomegaly', 'pulmonary_nodules', 
        'pleural_effusion', 'rtm', 'focal_caudodorsal_lung', 'focal_perihilar', 
        'pulmonary_hypoinflation', 'right_sided_cardiomegaly', 'pericardial_effusion', 
        'bronchiectasis', 'pulmonary_vessel_enlargement', 'left_sided_cardiomegaly',
        'thoracic_lymphadenopathy', 'esophagitis', 'vhs_v2'
    ]
    
    # Store results for all classifiers
    results = []
    
    print("\nAnalyzing classifiers...")
    for classifier in classifiers:
        manual_col = classifier
        ai_col = f"AI_{classifier}"
        
        # Check if both columns exist
        if manual_col not in df.columns:
            print(f"Warning: Manual column '{manual_col}' not found")
            continue
        if ai_col not in df.columns:
            print(f"Warning: AI column '{ai_col}' not found")
            continue
        
        print(f"  Processing {classifier}...")
        
        # Clean and prepare scores
        manual_scores, ai_scores = clean_scores(df, manual_col, ai_col)
        
        # Calculate metrics
        metrics = calculate_metrics(manual_scores, ai_scores)
        
        # Add classifier name to results
        metrics['Classifier'] = classifier
        results.append(metrics)
    
    # Create summary DataFrame
    summary_df = pd.DataFrame(results)
    
    # Reorder columns for better readability
    column_order = [
        'Classifier', 'TP', 'TN', 'FP', 'FN', 
        'Accuracy', 'Precision', 'Recall', 'Specificity', 'F1_Score'
    ]
    summary_df = summary_df[column_order]
    
    # Save results
    output_file = "CMatrix.xlsx"
    print(f"\nSaving confusion matrix summary to: {output_file}")
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
                 # Add detailed confusion matrices for each classifier
        for classifier in classifiers:
             manual_col = classifier
             ai_col = f"AI_{classifier}"
             
             if manual_col in df.columns and ai_col in df.columns:
                 manual_scores, ai_scores = clean_scores(df, manual_col, ai_col)
                 cm = confusion_matrix(manual_scores, ai_scores, labels=[0, 1])
                 
                 # Create confusion matrix DataFrame
                 cm_df = pd.DataFrame(
                     cm,
                     index=['Manual Negative', 'Manual Positive'],
                     columns=['AI Negative', 'AI Positive']
                 )
                 
                 # Save to Excel sheet
                 sheet_name = classifier[:31]  # Excel sheet name limit
                 cm_df.to_excel(writer, sheet_name=sheet_name)
    
    print("Confusion matrix analysis complete!")
    print(f"\nSummary of results:")
    print(summary_df.to_string(index=False))

def main():
    create_confusion_matrix_summary()

if __name__ == "__main__":
    main() 
