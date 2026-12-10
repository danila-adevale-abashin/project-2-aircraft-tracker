from src.api.aeroplanes_api import AeroplanesAPI
from src.models.aeroplane import Aeroplane
from src.storage.json_saver import JSONSaver


def filter_aeroplanes(aeroplanes: list[Aeroplane], countries: list[str]) -> list[Aeroplane]:
    """Фильтрует самолёты по стране регистрации."""
    if not countries:
        return aeroplanes
    return [a for a in aeroplanes if a.origin_country in countries]


def get_aeroplanes_by_altitude(aeroplanes: list[Aeroplane], alt_range: str) -> list[Aeroplane]:
    """Фильтрует самолёты по диапазону высот (например, '1000-5000')."""
    try:
        low, high = map(float, alt_range.split("-"))
    except (ValueError, AttributeError):
        return aeroplanes
    return [
        a for a in aeroplanes
        if a.baro_altitude is not None and low <= a.baro_altitude <= high
    ]


def sort_aeroplanes(aeroplanes: list[Aeroplane]) -> list[Aeroplane]:
    """Сортирует по высоте по убыванию."""
    return sorted(aeroplanes, key=lambda a: a.baro_altitude or 0, reverse=True)


def get_top_aeroplanes(aeroplanes: list[Aeroplane], top_n: int) -> list[Aeroplane]:
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: list[Aeroplane]) -> None:
    for a in aeroplanes:
        print(a)


def user_interaction() -> None:
    """Взаимодействие с пользователем через консоль."""
    api = AeroplanesAPI()
    saver = JSONSaver()

    country = input("Введите название страны: ")

    try:
        raw_data = api.get_aeroplanes(country)
    except Exception as e:
        print(f"Ошибка при получении данных: {e}")
        return

    aeroplanes = Aeroplane.cast_to_object_list(raw_data)
    if not aeroplanes:
        print("Самолёты не найдены.")
        return

    # Сохраняем все самолёты в файл
    for a in aeroplanes:
        saver.add_aeroplane(a)

    # Запрашиваем параметры для топа
    try:
        top_n = int(input("Введите количество самолётов для вывода в топ N: "))
    except ValueError:
        print("Некорректное число. Будет выведено 5 самолётов.")
        top_n = 5

    filter_words = input("Введите страны для фильтрации (через запятую): ").split(",")
    filter_words = [w.strip() for w in filter_words if w.strip()]

    alt_range = input("Введите диапазон высот (например, 1000-5000): ")

    # Применяем фильтры
    filtered = filter_aeroplanes(aeroplanes, filter_words)
    ranged = get_aeroplanes_by_altitude(filtered, alt_range)
    sorted_planes = sort_aeroplanes(ranged)
    top_planes = get_top_aeroplanes(sorted_planes, top_n)

    print("\n=== Топ самолётов ===")
    print_aeroplanes(top_planes)


if __name__ == "__main__":
    user_interaction()