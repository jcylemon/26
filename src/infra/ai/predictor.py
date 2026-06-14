import numpy as np
from keras.models import Sequential
from src.infra.ai.manager import load_saved_model

LABELS = {
    0: "LOW",
    1: "MEDIUM",
    2: "HIGH",
}


def predict(price: float, stock: int, sales: int) -> str:
    model: Sequential = load_saved_model()
    features = np.array([[price, stock, sales]])
    prediction = model.predict(features, verbose=0)
    label = int(np.argmax(prediction))
    return LABELS[label]
