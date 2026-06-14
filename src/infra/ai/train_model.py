from src.infra.db.session import DBSession
from src.infra.ai.dataset_builder import build_dataset
from src.infra.ai.trainer import train
from src.infra.ai.manager import save_model


def main():
    db = DBSession()

    try:
        X, y = build_dataset(db)
        model = train(X, y)
        save_model(model)
        print("Model training completed")
    finally:
        db.close()


if __name__ == "__main__":
    main()
