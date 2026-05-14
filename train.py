import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from utils import load_data, save_model
from features import create_features
from model import build_model


def main():
    mlflow.start_run()

    df = load_data('data/sample_data.csv')
    df = create_features(df)

    X = df.drop('failure', axis=1)
    y = df['failure']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = build_model()
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    report = classification_report(y_test, preds, output_dict=True)

    mlflow.log_metric("f1_score", report["1"]["f1-score"])

    mlflow.sklearn.log_model(model, "model")

    save_model(model, "model.pkl")

    print(report)

    mlflow.end_run()


if _name_ == "_main_":
    main()