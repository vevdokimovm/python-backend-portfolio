"""Модуль предсказания настроения сообщения по модели."""


class SomeModel:
    # pylint: disable=too-few-public-methods
    """Заглушка модели. Реализует метод predict()."""

    def predict(self, message: str) -> float:
        """
        Простейшая реализация модели.
        Если сообщение содержит "Чапаев", возвращаем 0.9,
        если содержит "Вулкан" – 0.2,
        иначе – 0.5.
        """
        if "Чапаев" in message:
            return 0.9
        if "Вулкан" in message:
            return 0.2
        return 0.5


def predict_message_mood(
    message: str, bad_threshold: float = 0.3, good_threshold: float = 0.8
) -> str:
    """
    Оценивает настроение сообщения:
      – возвращает "неуд", если оценка меньше bad_threshold;
      – возвращает "отл", если оценка больше good_threshold;
      – возвращает "норм" в остальных случаях.
    """
    model = SomeModel()
    score = model.predict(message)
    if score < bad_threshold:
        return "неуд"
    if score > good_threshold:
        return "отл"
    return "норм"
