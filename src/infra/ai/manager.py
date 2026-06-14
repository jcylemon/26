import os
from keras.models import load_model, Sequential

MODEL_PATH = "src/infra/ai/models/demand.keras"


def save_model(model: Sequential):
    model.save(MODEL_PATH)


def load_saved_model():
    return load_model(MODEL_PATH)
