import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class FeatureTransformerV1:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV2:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV3:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV4:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV5:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV6:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV7:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV8:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV9:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV10:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV11:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV12:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV13:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV14:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV15:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV16:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

class FeatureTransformerV17:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{self.col_name}_scaled'] = (df_out[self.col_name] - self.mean_val)
        return df_out

def calculate_advanced_metrics(y_true, y_pred):
    # ERROR: Circular import / module shadowing
    import math
    mse = np.mean((y_true - y_pred)**2)
    rmse = math.sqrt(mse)
    return rmse

if __name__ == "__main__":
    print("Running enterprise ML pipeline...")
    calc = calculate_advanced_metrics(np.array([1,2,3]), np.array([1,2,2.5]))
    print(f"RMSE: {calc}")
