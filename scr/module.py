"""Блокировка предупрежденией"""
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

"""ИМПОРТ БИБЛИОТЕК"""
from scr import get_data #получение данный для модели ИИ
from scr.get_path_project import get_path # получение пути для сохранения модели
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense, Dropout

FULL_DATA = get_data.get_processed_data()
FULL_PATH = f"{get_path()}\\models\\basic_model.keras"

def save_model_keras(model, path): # Сохранение модели
    model.save(path)

def generate_basic_model(data): # Создание модели ИИ через слои(более детальный)
    global FULL_PATH
    X_train, x_test, y_train, y_test = data
    model = Sequential([
        Dense(64, activation='relu'),
        Dropout(0.1),
        Dense(1, activation='sigmoid')
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    history = model.fit(X_train, y_train, verbose=1, epochs=10, validation_data=(x_test, y_test))
    save_model_keras(model, FULL_PATH)
    return (model, history) # 1 - модель, 2 - история обучения этой модели

def get_result_scheme(): #метод для визуализации результата модели
    global FULL_DATA
    # Создание и выявление точности модели
    X_train, x_test, y_train, y_test = FULL_DATA
    basic_model, history_learn = generate_basic_model(FULL_DATA)
    acc = basic_model.evaluate(x_test, y_test)[1]
    print(f'ТОЧНОСТЬ МОДЕЛЕЙ:\n1) Basic_model: {round(acc * 100, 2)}')
    return (history_learn, acc)

def get_result(): # Метод для получения точности модели и саму модель
    global FULL_DATA, FULL_PATH
    # Создание и выявление точности модели
    X_train, x_test, y_train, y_test = FULL_DATA

    if not os.path.exists(FULL_PATH):
        basic_model, _ = generate_basic_model(FULL_DATA)
    else:
        basic_model = load_model(FULL_PATH)

    acc = basic_model.evaluate(x_test, y_test)[1]

    print(f'ТОЧНОСТЬ МОДЕЛЕЙ:\n1) Basic_model: {round(acc * 100, 2)}')
    return (acc, basic_model)



#print(get_result())

