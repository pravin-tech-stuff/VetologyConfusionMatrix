from openpyxl import Workbook

columns = [
    "CaseID", "Link to AI PDF", "Rad Report", "STG_ALT_CaseID",
    "Findings (original radiologist report)", "Findings (AI report)",
    "Conclusions (original radiologist report)", "Recommendations (original radiologist report)",
    "Original Radiologist", "Conclusions (AI report)", "Recommendations (AI report)",
    "False Negative", "False Positive", "True Positive", "True Negative",
    "perihilar_infiltrate", "pneumonia", "bronchitis", "interstitial", "diseased_lungs",
    "hypo_plastic_trachea", "cardiomegaly", "pulmonary_nodules", "pleural_effusion", "rtm",
    "focal_caudodorsal_lung", "focal_perihilar", "pulmonary_hypoinflation",
    "right_sided_cardiomegaly", "pericardial_effusion", "bronchiectasis",
    "pulmonary_vessel_enlargement", "left_sided_cardiomegaly",
    "thoracic_lymphadenopathy", "esophagitis", "vhs_v2"
]

def create_matrix_file(output_path, column_headers):
    print("🛠️ Creating Excel file...")
    wb = Workbook()
    ws = wb.active
    ws.title = "Confusion Matrix"

    for col_num, header in enumerate(column_headers,start=1):
        ws.cell(row=1, column=col_num,value=header)

    wb.save(output_path)

    print(f"✅ New Excel file created at: {output_path}")

if __name__ == "__main__":
        create_matrix_file("Confusion_Matrix.xlsx",columns)