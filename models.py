from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import joblib

class AlcoholLogisticModel:
    def __init__(self, **kwargs):
        self.model = LogisticRegression(**kwargs)
    

    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)

    def predict(self, X_test):
        return self.model.predict(X_test)

    def evaluate(self, X_test, y_test):
        y_pred = self.predict(X_test)
        print("Matriz de confusión:")
        print(confusion_matrix(y_test, y_pred))
        print("\nReporte de Clasificación:")
        print(classification_report(y_test, y_pred))

    def save_model(self, path='modelo_logistico.pkl'):
        joblib.dump(self.model, path)

    def load_model(self, path='modelo_logistico.pkl'):
        self.model = joblib.load(path)
