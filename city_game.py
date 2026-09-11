import json
import logging
from pathlib import Path


logger = logging.getLogger(__name__)

DATA_FILE = Path(__file__).with_name("cities.json")
IGNORED_LAST_LETTERS = {"ь", "ъ", "ы", "й"}


def load_cities() -> list[dict] | None:
    try:
        with DATA_FILE.open(encoding="utf-8") as file:
            cities = json.load(file)
    except FileNotFoundError:
        logger.critical("Игра не может начаться: файл cities.json не найден")
        return None
    except json.JSONDecodeError:
        logger.critical("Игра не может начаться: файл cities.json повреждён")
        return None

    return cities


def get_city_names(cities: list[dict]) -> set[str]:
    return {
        city["name"].strip().lower()
        for city in cities
        if isinstance(city, dict) and isinstance(city.get("name"), str)
    }


def next_letter(city: str) -> str:
    for letter in reversed(city.lower()):
        if letter.isalpha() and letter not in IGNORED_LAST_LETTERS:
            return letter
    return ""


def choose_computer_city(available_cities: set[str], required_letter: str) -> str | None:
    suitable_cities = sorted(
        city for city in available_cities if city.startswith(required_letter)
    )
    return suitable_cities[0] if suitable_cities else None


def play_game() -> None:
    cities = load_cities()
    if cities is None:
        return

    available_cities = get_city_names(cities)
    used_cities: set[str] = set()
    logger.info("Игра началась: загружено городов %d", len(available_cities))
    print("Игра 'Города'. Для выхода введите 'выход'.")

    required_letter = ""
    while True:
        prompt = "Назовите город"
        if required_letter:
            prompt += f" на букву '{required_letter.upper()}'"
        try:
            user_city = input(f"{prompt}: ").strip().lower()
        except EOFError:
            logger.info("Игра завершена: ввод закончился")
            print("Игра завершена.")
            return

        if user_city == "выход":
            logger.info("Игра завершена: игрок вышел по команде")
            print("Игра завершена.")
            return

        if user_city not in available_cities:
            print("Такого города нет в датасете.")
            continue
        if user_city in used_cities:
            print("Этот город уже называли.")
            continue
        if required_letter and not user_city.startswith(required_letter):
            print(f"Город должен начинаться на букву '{required_letter.upper()}'.")
            continue

        used_cities.add(user_city)
        available_cities.remove(user_city)
        logger.debug("Ход игрока: %s", user_city)

        required_letter = next_letter(user_city)
        computer_city = choose_computer_city(available_cities, required_letter)
        if computer_city is None:
            logger.info("Игрок победил: компьютер не нашёл подходящий город")
            logger.info("Игра завершена")
            print("Вы победили: компьютер не смог сделать ход.")
            return

        used_cities.add(computer_city)
        available_cities.remove(computer_city)
        logger.debug("Ход компьютера: %s", computer_city)
        print(f"Компьютер: {computer_city.title()}")
        required_letter = next_letter(computer_city)