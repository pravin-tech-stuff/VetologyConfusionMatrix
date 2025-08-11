import pandas as pd
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import time

# Loading environment variables
load_dotenv()

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI()

# Load the prompt config file. There are 21 classifiers in this file
with open('classifier_prompts.json', 'r') as f:
    prompts = json.load(f)

# Getting all the prompts from the configuration file into a dictionary
prompt_dict = {}
for item in prompts:
    prompt_dict.update(item)

def classify_finding(finding_text, classifier_name):
    """
    Classify a finding using the specified classifier.
    
    Args:
        finding_text (str): The radiologist finding column text for each case id.
        classifier_name (str): Name of the classifier to use
        
    Returns:
        str: Classification result (positive, negative, or unknown)
        I will consider all the unknowns as negatives while creating the confusion matrix.
    """
    if classifier_name not in prompt_dict:
        print(f"Warning: Classifier '{classifier_name}' not found in prompts")
        return "unknown"
    
    # Get the prompt for this classifier
    raw_prompt = prompt_dict[classifier_name]
    
    # Format the prompt with the actual finding
    final_prompt = raw_prompt.replace("{finding_text}", finding_text.strip())
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "user",
                    "content": final_prompt
                }
            ],
            max_tokens=10,  # We only need a short response
            temperature=0.1  # Low temperature for consistent results
        )
        
        result = response.choices[0].message.content.strip().lower()
        
        # Clean up the result
        if "positive" in result:
            return "positive"
        elif "negative" in result:
            return "negative"
        else:
            return "unknown"
            
    except Exception as e:
        print(f"Error classifying with {classifier_name}: {str(e)}")
        return "unknown"

def process_excel_file(excel_file_path, output_file_path=None):
    # Read the Excel file
    print(f"Reading Excel file: {excel_file_path}")
    df = pd.read_excel(excel_file_path)
    
    # Check if 'Findings (original radiologist report)' column exists
    findings_column = 'Findings (original radiologist report)'
    if findings_column not in df.columns:
        print(f"Error: Column '{findings_column}' not found in the Excel file.")
        print(f"Available columns: {list(df.columns)}")
        return
    
    # List of classifiers to process
    classifiers = [
        'perihilar_infiltrate', 'pneumonia', 'bronchitis', 'interstitial', 
        'diseased_lungs', 'hypoplastic_trachea', 'cardiomegaly', 'pulmonary_nodules', 
        'pleural_effusion', 'rtm', 'focal_caudodorsal_lung', 'focal_perihilar', 
        'pulmonary_hypoinflation', 'right_sided_cardiomegaly', 'pericardial_effusion', 
        'bronchiectasis', 'pulmonary_vessel_enlargement', 'left_sided_cardiomegaly',
        'thoracic_lymphadenopathy', 'esophagitis', 'vhs_v2'
    ]
    
    # Process each row
    for index, row in df.iterrows():
        print(f"\nProcessing row {index + 1}/{len(df)}")
        
        finding_text = str(row[findings_column])
        if pd.isna(finding_text) or finding_text.strip() == "":
            print(f"  Skipping row {index + 1} - no finding text")
            continue
        
        
        # Process each classifier
        for classifier in classifiers:
            ai_column_name = f"AI_{classifier}"
            
            print(f"    Classifying with {classifier}...")
            result = classify_finding(finding_text, classifier)
            
            # Add the result to the dataframe
            df.at[index, ai_column_name] = result
            
            print(f"      Result: {result}")
            
            # Add a small delay to avoid rate limiting
            time.sleep(0.5)
    
    # Save the results
    if output_file_path is None:
        output_file_path = excel_file_path.replace('.xlsx', '_with_AI_scores.xlsx')
    
    print(f"\nSaving results to: {output_file_path}")
    df.to_excel(output_file_path, index=False)
    print("Processing complete!")

def main():
    excel_file = "ConfusionMatrix_Pravin.xlsx"
    
    if not os.path.exists(excel_file):
        print(f"Error: File '{excel_file}' not found in the current directory.")
        return
    
    # Create timestamp for unique filename
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    output_file = f"ConfusionMatrix_Pravin_with_AI_scores_{timestamp}.xlsx"
    
    print(f"Output will be saved as: {output_file}")
    
    # Process the file
    process_excel_file(excel_file, output_file)

if __name__ == "__main__":
    main() 
