import sys
import pandas as pd
import os

def read_excel(file_path):
    print(f"🔍 Checking file: {file_path}")
    if not os.path.exists(file_path):
        print("❌ File does not exist.")
        return
    
    if not file_path.endswith((".xlsx", ".xls")):
        print("❌ Invalid file format. Please provide an Excel file (.xlsx or .xls).")
        return
    
    try:
        df = pd.read_excel(file_path)
        print("✅ Excel file read successfully!\n")
        print(df.head())
    except Exception as e:
        print(f"❌ Error reading Excel file: {e}")


if __name__ == "__main__":
    print(f"🛠 Arguments received: {sys.argv}")
    
    if len(sys.argv) != 2:
        print("⚠️ Usage: python main.py <path_to_excel_file>")
    else:
        file_path = sys.argv[1]
        read_excel(file_path)
