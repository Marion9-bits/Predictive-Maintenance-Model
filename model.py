from xgboost import XGBClassifier
from sklearn.model_selection import RandomizedSearchCV


def build_model():
    model = XGBClassifier(objective='binary:logistic')

    params = {
        'max_depth': [3, 5, 7, 9],
        'learning_rate': [0.01, 0.05, 0.1],
        'n_estimators': [100, 200, 300],
        'subsample': [0.7, 0.9, 1]
    }

    return RandomizedSearchCV(
        model,
        params,
        n_iter=10,
        cv=3,
        scoring='f1',
        n_jobs=-1
    )