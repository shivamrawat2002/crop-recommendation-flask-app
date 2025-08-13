## Crop Recommendation Flask Demo App

A minimal Flask web app that predicts the best crop to grow based on soil and weather features using a RandomForest model trained on the Crop Recommendation dataset.

### Features
- **Web UI**: Simple form to enter inputs and view the predicted crop.
- **API endpoint**: `POST /predict` accepts form fields and returns a rendered result.
- **Train script**: Re-generate `model.pkl` from `Dataset/Crop_recommendation.csv`.

### Tech Stack
- **Python** (Flask, scikit-learn, numpy, pandas)

### Project Structure
```text
Build a demo app using Flask/
├─ Dataset/
│  └─ Crop_recommendation.csv
├─ static/
│  └─ styles.css
├─ template/
│  ├─ app.py          # Flask app (serves templates from this folder)
│  ├─ index.html      # UI form
│  ├─ model.py        # Training script to create model.pkl
│  └─ model.pkl       # Trained model (created by model.py)
└─ venv/              # Python virtual environment (Windows, included here)
```

### Setup

You can either use the included Windows virtual environment or create your own environment.

- **Option A: Use existing venv (Windows PowerShell)**
```powershell
cd "C:\Users\Shivam Rawat\Desktop\BlackCoffer_Demo_projects\Build a demo app using Flask"
venv\Scripts\Activate.ps1
```

- **Option B: Create a fresh venv and install dependencies**
```powershell
cd "C:\Users\Shivam Rawat\Desktop\BlackCoffer_Demo_projects\Build a demo app using Flask"
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install flask scikit-learn numpy pandas
```

### Run the App
```powershell
# From the project root
venv\Scripts\python.exe template\app.py
# or, if using your own venv
python template\app.py
```

Then open `http://127.0.0.1:5000/` in your browser.

### Using the App
- **Web UI**: Fill in the fields and click Predict.
- **API**: Submit a form POST to `/predict` with fields:
  - `N`, `P`, `K`, `temp`, `humidity`, `ph`, `rainfall`

Example (PowerShell curl):
```powershell
curl -Method POST -Uri http://127.0.0.1:5000/predict -Body @{
  N=90; P=42; K=43; temp=20.88; humidity=82.00; ph=6.50; rainfall=202.94
}
```

### Retrain or Regenerate the Model
The training script reads the dataset and writes `template/model.pkl`.

```powershell
# Ensure the dataset exists at Dataset/Crop_recommendation.csv
python template\model.py
```

If you encounter a scikit-learn version mismatch when loading `model.pkl`, regenerate it in your current environment using the command above.

### Troubleshooting
- **model.pkl not found or cannot be opened**: The app now loads the model using an absolute path inside `template/`. Ensure `template/model.pkl` exists, or run `python template\model.py` to create it.
- **scikit-learn incompatibility (pickle error on load)**: Retrain the model by running `template/model.py` in the same environment you use to run the app.
- **Static CSS not loading**: The template uses `{{ url_for('static', filename='styles.css') }}` and the app registers `static/` correctly. Ensure the `static/styles.css` file exists.
- **Input errors**: All seven inputs must be numeric. The model expects a single row shaped as 2D input; the app handles this automatically when the form is filled correctly.

### Notes
- The Flask app uses `template/` as the template folder and `static/` for static assets.
- The prediction text renders the first predicted label: "The predicted crop is: <label>".


