import sqlite3
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import os
from datetime import datetime

class StudentPerformanceModel:
    def __init__(self, db_path='student_data.db'):
        self.db_path = db_path
        self.model = None
        self.scaler = None
        self.feature_columns = None
        self.model_path = 'student_performance_model.pkl'
        self.scaler_path = 'scaler.pkl'
    
    def load_data_from_db(self):
        """Load data from SQLite database"""
        conn = sqlite3.connect(self.db_path)
        
        # Load student records with their performance metrics
        query = '''
        SELECT 
            sr.student_id,
            sr.cgpa,
            sr.total_credits,
            sr.semester,
            a.attendance_percentage,
            pm.assignment_score,
            pm.mid_term_score,
            pm.final_exam_score,
            pm.project_score,
            pm.participation_score,
            pm.predicted_gpa
        FROM student_records sr
        LEFT JOIN attendance a ON sr.student_id = a.student_id
        LEFT JOIN performance_metrics pm ON sr.student_id = pm.student_id
        '''
        
        df = pd.read_sql_query(query, conn)
        conn.close()
        
        # Handle missing values
        df = df.fillna(df.mean(numeric_only=True))
        
        print(f"✓ Loaded {len(df)} student records from database")
        return df
    
    def preprocess_data(self, df):
        """Data preprocessing and feature selection"""
        # Define features and target
        features = [
            'attendance_percentage', 
            'assignment_score', 
            'mid_term_score',
            'final_exam_score', 
            'project_score', 
            'participation_score',
            'semester',
            'total_credits'
        ]
        
        target = 'predicted_gpa'
        
        # Remove rows with NaN values
        df = df[features + [target]].dropna()
        
        X = df[features]
        y = df[target]
        
        print(f"✓ Features selected: {features}")
        print(f"✓ Data shape after preprocessing: {X.shape}")
        
        return X, y, features
    
    def train_model(self):
        """Train the machine learning model"""
        # Load and preprocess data
        df = self.load_data_from_db()
        X, y, features = self.preprocess_data(df)
        
        self.feature_columns = features
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Standardize features
        self.scaler = StandardScaler()
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train Random Forest model
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test_scaled)
        
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print("\n" + "="*50)
        print("MODEL TRAINING COMPLETE")
        print("="*50)
        print(f"✓ Model Type: Random Forest Regressor")
        print(f"✓ Training Samples: {len(X_train)}")
        print(f"✓ Test Samples: {len(X_test)}")
        print(f"\n📊 MODEL PERFORMANCE METRICS:")
        print(f"   - R² Score: {r2:.4f}")
        print(f"   - Mean Absolute Error (MAE): {mae:.4f}")
        print(f"   - Root Mean Squared Error (RMSE): {rmse:.4f}")
        print(f"   - Mean Squared Error (MSE): {mse:.4f}")
        print("="*50 + "\n")
        
        # Save model and scaler
        self.save_model()
    
    def save_model(self):
        """Save trained model and scaler"""
        with open(self.model_path, 'wb') as f:
            pickle.dump(self.model, f)
        
        with open(self.scaler_path, 'wb') as f:
            pickle.dump(self.scaler, f)
        
        print(f"✓ Model saved to: {self.model_path}")
        print(f"✓ Scaler saved to: {self.scaler_path}")
    
    def load_model(self):
        """Load pre-trained model and scaler"""
        if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
            with open(self.model_path, 'rb') as f:
                self.model = pickle.load(f)
            
            with open(self.scaler_path, 'rb') as f:
                self.scaler = pickle.load(f)
            
            print("✓ Model loaded from disk")
            return True
        return False
    
    def predict_performance(self, student_data):
        """Predict student performance
        
        Args:
            student_data: dict with keys matching feature_columns
        """
        if self.model is None:
            self.load_model()
        
        # Create DataFrame with proper feature order
        features_order = [
            'attendance_percentage', 
            'assignment_score', 
            'mid_term_score',
            'final_exam_score', 
            'project_score', 
            'participation_score',
            'semester',
            'total_credits'
        ]
        
        data_array = [student_data.get(feature, 0) for feature in features_order]
        data_array = np.array(data_array).reshape(1, -1)
        
        # Scale and predict
        data_scaled = self.scaler.transform(data_array)
        prediction = self.model.predict(data_scaled)[0]
        
        # Clamp prediction between 0 and 4.0 (standard GPA range)
        prediction = max(0, min(4.0, prediction))
        
        return prediction
    
    def get_feature_importance(self):
        """Get feature importance from the model"""
        if self.model is None:
            self.load_model()
        
        features_order = [
            'attendance_percentage', 
            'assignment_score', 
            'mid_term_score',
            'final_exam_score', 
            'project_score', 
            'participation_score',
            'semester',
            'total_credits'
        ]
        
        importance = self.model.feature_importances_
        
        feature_importance_dict = {
            feature: float(importance[i]) 
            for i, feature in enumerate(features_order)
        }
        
        return feature_importance_dict

if __name__ == '__main__':
    print("\n🚀 Starting Model Training...\n")
    model = StudentPerformanceModel()
    model.train_model()
    print("✓ Model ready for predictions!")
