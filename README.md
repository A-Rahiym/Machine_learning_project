# Maternal Health Risk Prediction

This project is a small machine learning app built with Streamlit. It uses patient input such as age, blood pressure, blood sugar, body temperature, and heart rate to predict a maternal health risk level.

The project includes:

- a Streamlit app for making predictions
- a maternal health dataset used for training and analysis
- a saved model file for reuse
- a notebook for data acquisition and processing

## How it works

The user enters a few basic health measurements, and the app returns one of three risk levels:

- Low Risk
- Mid Risk
- High Risk

## Files

- app.py - the Streamlit application
- Maternal_Health_Risk_Data_Set.csv - the dataset
- maternal_health_risk_model.joblib - saved model artifact
- Week_2_Data_aquisiton and processing.ipynb - data processing notebook

## Run the app

1. Install the dependencies from requirements.txt
2. Start the app with Streamlit

```bash
streamlit run app.py
```

## Note

This project is meant for educational and informational purposes only and should not be used as a replacement for professional medical advice.