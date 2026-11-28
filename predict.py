
import joblib
import pandas as pd

# Load the trained model
MODEL_PATH = "formation_prediction_model.joblib"

loaded_model = joblib.load(MODEL_PATH)

# Features required by the model
FEATURES = [
    'GR', 'RHOB', 'NPHI', 'RDEP',
    'RMED', 'DTC', 'SP', 'CALI',
    'PEF', 'ROP', 'MUDWEIGHT'
]


def predict_formation(well_log_data):

    # Check required columns
    missing_columns = [
        col for col in FEATURES
        if col not in well_log_data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Select features in correct order
    input_data = well_log_data[FEATURES].copy()

    # Predict formations
    predictions = loaded_model.predict(input_data)

    # Calculate model probabilities
    probabilities = loaded_model.predict_proba(input_data)

    confidence = probabilities.max(axis=1) * 100

    # Return results
    results = well_log_data.copy()

    results['Predicted_Formation'] = predictions

    results['Model_Probability_Percent'] = confidence.round(2)

    return results
