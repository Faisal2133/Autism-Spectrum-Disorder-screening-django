import joblib
import pandas as pd
import numpy as np
import os
from django.conf import settings

class ASDPredictor:
    def __init__(self):
        # Get the path to your model file
        model_path = os.path.join(settings.BASE_DIR, 'asd_svm_model.pkl')
        
        try:
            # Load the model pipeline
            self.pipeline = joblib.load(model_path)
            self.model = self.pipeline['model']
            self.scaler = self.pipeline['scaler']
            self.feature_columns = self.pipeline['feature_columns']
            self.training_columns = self.pipeline['training_columns']
            self.is_loaded = True
        except Exception as e:
            self.is_loaded = False
            print(f"Error loading model: {e}")
    
    def predict(self, input_data):
        """
        Predict ASD for new input data
        input_data: dictionary with feature values
        """
        if not self.is_loaded:
            return {'error': 'Model not loaded'}
        
        try:
            # Convert input to DataFrame
            input_df = pd.DataFrame([input_data])
            
            # Ensure all required features are present
            for feature in self.feature_columns:
                if feature not in input_df.columns:
                    input_df[feature] = 0  # Default value
            
            # Select only the required features
            input_df = input_df[self.feature_columns]
            
            # Handle categorical variables
            categorical_cols = input_df.select_dtypes(include=['object', 'category']).columns.tolist()
            if categorical_cols:
                input_df = pd.get_dummies(input_df, columns=categorical_cols, drop_first=True)
            
            # Ensure column structure matches training
            missing_cols = set(self.training_columns) - set(input_df.columns)
            for col in missing_cols:
                input_df[col] = 0
            
            input_df = input_df[self.training_columns]
            
            # Scale features
            input_scaled = self.scaler.transform(input_df)
            
            # Make prediction
            prediction = self.model.predict(input_scaled)[0]
            probability = self.model.predict_proba(input_scaled)[0]
            
            return {
                'success': True,
                'prediction': int(prediction),
                'probability_asd': float(probability[1]),
                'probability_non_asd': float(probability[0]),
                'confidence': 'High' if max(probability) > 0.8 else 'Medium' if max(probability) > 0.6 else 'Low',
                'message': 'ASD Positive' if prediction == 1 else 'ASD Negative'
            }
            
        except Exception as e:
            return {'error': str(e)}

# Create singleton instance
asd_predictor = ASDPredictor()