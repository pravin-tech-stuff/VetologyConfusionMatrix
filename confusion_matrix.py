import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score, precision_score, recall_score, f1_score
import os

class ConfusionMatrixAnalyzer:
    def __init__(self, excel_file_path):
        """
        Initialize the ConfusionMatrixAnalyzer with the Excel file path.
        Reads only the first sheet.
        
        Args:
            excel_file_path (str): Path to the Excel file containing confusion matrix data
        """
        self.excel_file_path = excel_file_path
        self.data = None
        self.load_first_sheet()
    
    def load_first_sheet(self):
        """
        Load only the first sheet from the Excel file.
        """
        try:
            # Read the first sheet from the Excel file
            self.data = pd.read_excel(self.excel_file_path, sheet_name=0)
            print(f"Successfully loaded first sheet from {self.excel_file_path}")
            print(f"Data shape: {self.data.shape}")
            print(f"Columns: {list(self.data.columns)}")
            
        except FileNotFoundError:
            print(f"Error: File '{self.excel_file_path}' not found.")
        except Exception as e:
            print(f"Error loading Excel file: {str(e)}")
    
    def display_data_info(self):
        """
        Display detailed information about the loaded data.
        """
        if self.data is None:
            print("No data loaded.")
            return
        
        print(f"\n=== Data Information ===")
        print(f"Shape: {self.data.shape}")
        print(f"Columns: {list(self.data.columns)}")
        print(f"Data types:\n{self.data.dtypes}")
        print(f"\nFirst 10 rows:")
        print(self.data.head(10))
        print(f"\nLast 5 rows:")
        print(self.data.tail())
    
    def analyze_confusion_matrix(self):
        """
        Analyze the confusion matrix data.
        """
        if self.data is None:
            print("No data loaded.")
            return
        
        print(f"\n=== Confusion Matrix Analysis ===")
        print(f"Data shape: {self.data.shape}")
        print(f"Columns: {list(self.data.columns)}")
        
        # Check if this looks like a confusion matrix
        if len(self.data.columns) >= 2 and len(self.data) >= 2:
            print("\nThis appears to be a confusion matrix or related data.")
            print("Data preview:")
            print(self.data.head(10))
            
            # Try to identify if this is a standard confusion matrix format
            numeric_cols = self.data.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 0:
                print(f"\nNumeric columns found: {list(numeric_cols)}")
                print("Summary statistics:")
                print(self.data[numeric_cols].describe())
        else:
            print("\nThis doesn't appear to be a standard confusion matrix format.")
    
    def plot_confusion_matrix(self, figsize=(10, 8)):
        """
        Create a heatmap visualization of the confusion matrix data.
        
        Args:
            figsize (tuple): Figure size (width, height)
        """
        if self.data is None:
            print("No data loaded.")
            return
        
        # Try to identify numeric columns for plotting
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) == 0:
            print("No numeric columns found for plotting.")
            return
        
        plt.figure(figsize=figsize)
        
        # If we have exactly 2 numeric columns, treat as 2D data
        if len(numeric_cols) == 2:
            plt.scatter(self.data[numeric_cols[0]], self.data[numeric_cols[1]], alpha=0.6)
            plt.xlabel(numeric_cols[0])
            plt.ylabel(numeric_cols[1])
            plt.title('Scatter Plot of Data')
        else:
            # Create heatmap for multiple numeric columns
            numeric_data = self.data[numeric_cols]
            sns.heatmap(numeric_data.corr(), annot=True, cmap='coolwarm', center=0)
            plt.title('Correlation Heatmap')
        
        plt.tight_layout()
        plt.show()
    
    def export_to_csv(self, output_path=None):
        """
        Export the data to CSV format.
        
        Args:
            output_path (str): Output file path (optional)
        """
        if self.data is None:
            print("No data loaded.")
            return
        
        if output_path is None:
            output_path = "confusion_matrix_data.csv"
        
        try:
            self.data.to_csv(output_path, index=False)
            print(f"Successfully exported data to '{output_path}'")
        except Exception as e:
            print(f"Error exporting to CSV: {str(e)}")
    
    def get_summary_stats(self):
        """
        Get summary statistics for the data.
        """
        if self.data is None:
            print("No data loaded.")
            return
        
        print(f"\n=== Summary Statistics ===")
        print(f"Shape: {self.data.shape}")
        print(f"Memory usage: {self.data.memory_usage(deep=True).sum() / 1024:.2f} KB")
        
        # Numeric summary
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            print(f"\nNumeric columns summary:")
            print(self.data[numeric_cols].describe())
        
        # Missing values
        missing_values = self.data.isnull().sum()
        if missing_values.sum() > 0:
            print(f"\nMissing values:")
            print(missing_values[missing_values > 0])
        else:
            print(f"\nNo missing values found.")
    
    def get_data(self):
        """
        Get the loaded data.
        
        Returns:
            pandas.DataFrame: The loaded data
        """
        return self.data


def main():
    """
    Main function to demonstrate usage of the ConfusionMatrixAnalyzer.
    """
    # Initialize the analyzer with the Excel file
    excel_file = "ConfusionMatrix_Pravin.xlsx"
    
    if not os.path.exists(excel_file):
        print(f"Error: File '{excel_file}' not found in the current directory.")
        return
    
    # Create analyzer and load first sheet
    analyzer = ConfusionMatrixAnalyzer(excel_file)
    
    # Display information about the data
    analyzer.display_data_info()
    
    # Analyze the confusion matrix
    analyzer.analyze_confusion_matrix()
    
    # Get summary statistics
    analyzer.get_summary_stats()
    
    # Export to CSV (uncomment if you want to export)
    # analyzer.export_to_csv()
    
    # Create visualization (uncomment if you want to see plots)
    # analyzer.plot_confusion_matrix()


if __name__ == "__main__":
    main() 