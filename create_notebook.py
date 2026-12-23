from pathlib import Path
import nbformat
folder=Path("notebooks")
folder.mkdir(exist_ok=True)

files = [
    "01_data_understanding.ipynb",
    "02_data_cleaning.ipynb",
    "03_data_preprocessing.ipynb",
    "04_random_forest.ipynb",
    "05_isolation_forest.ipynb",
    "06_model_evaluation.ipynb"
]
for file in files:
    path=folder/file
    if not path.exists():
        notebook=nbformat.v4.new_notebook()
        nbformat.write(notebook,path)
        print("Created:",path)
print("Notebooks ready")