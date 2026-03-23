import shap
import pandas as pd

def run_shap_analysis(model, X):

    # TreeExplainer 생성
    explainer = shap.TreeExplainer(model)

    # SHAP 값 계산
    shap_values = explainer.shap_values(X)

    return explainer, shap_values