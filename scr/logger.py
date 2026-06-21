"""ИМПОРТ БИБЛИОТЕКИ ДЛЯ ЛОГИРОВАНИЯ"""
import logging


LEVELS = ['info', 'warning', 'warn', 'error', 'fatal', 'critical'] # Все доступные уровни логгера
TYPE_WORK = ['a', 'w'] # Тип записи в файл: a - добавить новую запись, w - очистить все предыдущие записи и добавить новую
DIR_FILES = 'loggers' # Название директории со всеми логгерами

"""Основные методы для взаимодействия с логгером"""
def create_logging(name, type_work): # Метод создания файла для записей с атрибутами: name - название файла, type_work - тип записи в файл
    logger_file = logging.getLogger(name)
    logger_file.setLevel(logging.INFO)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    file_log = logging.FileHandler(filename=f"{name}.log", mode=type_work)

    formatter_log = logging.Formatter("%(asctime)s %(levelname)s %(message)s")

    file_log.setFormatter(formatter_log)
    console_handler.setFormatter(formatter_log)

    logger_file.addHandler(file_log)
    logger_file.addHandler(console_handler)
    return logger_file

def set_message(logger, message, level): # Добавление записи по уровню. logger - объект логгера от метода create_logging, message - запись, level - приоритет записи
    if level == 'info': logger.info(message)
    elif level == 'warning': logger.warning(message)
    elif level == 'warn': logger.warn(message)
    elif level == 'error': logger.error(message)
    elif level == 'fatal': logger.fatal(message)
    elif level == 'critical': logger.critical(message)
    else: print('Ошибка! Нет такого типа логгера!')


"""Пример использования"""
file_name = f'{DIR_FILES}/example_name' # Название файла без расширения
logger = create_logging(file_name, 'a') # Создание объекта логгера
set_message(logger, 'тестовое сообщение', 'warning') # Добавление записи по уровню приоритета



