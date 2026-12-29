import pandas as pd
import sklearn
import numpy as np

def load_config():
    pass

def load_data():
    import pandas as pd
    data = pd.read_excel("./assets/data.xlsx")

def compute_baseline_metrics(tables: dict):
    pass

def build_features(tables: dict, baseline: pd.DataFrame):
    pass

def train_forecaster(features: pd.DataFrame):
    pass

def predict_bounds(model, features: pd.DataFrame, prospective: pd.DataFrame):
    pass

def main():
    pass