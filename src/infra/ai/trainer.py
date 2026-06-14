from keras.models import Sequential
from keras.layers import Dense
import numpy as np
from numpy.typing import NDArray
from src.infra.ai.manager import save_model


def train(
    X: NDArray[np.float32] | np.ndarray,
    y: NDArray[np.int32] | np.ndarray,
) -> Sequential:
    model = Sequential(
        [
            Dense(16, activation="relu", input_shape=(X.shape[1],)),
            Dense(8, activation="relu"),
            Dense(3, activation="softmax"),
        ]
    )

    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )

    model.fit(X, y, epochs=20, batch_size=8, verbose=1)

    save_model(model)

    return model
