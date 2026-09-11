import logging
from logging.handlers import RotatingFileHandler

from city_game import play_game


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(),
        RotatingFileHandler(
            "game.log",
            maxBytes=1_000_000,
            backupCount=3,
            encoding="utf-8",
        ),
    ],
)

logger = logging.getLogger(__name__)


def main() -> None:
    logger.info("Запуск игры")
    play_game()


if __name__ == "__main__":
    main()
