# RAVEN: Помощник по нахождению спама.

## Краткое инфо:

Этот репозиторий содержит несколько других репозиторий, которые непосредственно связаны между собой. 

Основная идея заключается в том, что виртуальный ворон будет активно "поедать" спам, поступающий на почту пользователя, тем самым ограждая его от нежелательных писем и повышая безопасность электронной переписки. 
Чем привлекает такое название? Ворон — это крайне умная птица, известная своими выдающимися когнитивными способностями и высоким уровнем сообразительности среди пернатых. Он поедает мертвые письма (спам), помогая сохранить порядок в истории сообщений пользователя. Таким образом, ворон становится не только стражем чистоты почтового ящика, но и олицетворением интеллектуального подхода к обработке электронной корреспонденции.

* _main_messager.py(Главный интерфейс):_

![img_1.png](img_1.png)

# Установка:
1) Установите проект на ваш пк
2) Через любой удобный вам редактор кода(можно через cmd) создайте 
виртуальное окружения для проекта: 

    `git clone https://github.com/max32323/RAVEN_SPAM_DETECTER.git`

    `python -m venv venv`

    `venv\Scripts\activate`

3) Установите все зависимости проекта:

    `pip install -r requirements.txt`


## Запуск: 

1) Для добавления почты откройте файл **edit_texts.py**:

![img_2.png](img_2.png)

Для добавления введите текст в главном окне с надписью: "Введите текст сообщения:". Затем в окне с надписью "Отправитель" введите отправителя сообщения. В конце нажмите кнопку "Добавить сообщение", чтобы добавить сообщение в базу данных. Для удаления сообщения можно воспользоваться кнопкой "Удалить последний", а  "удалить все записи" для очистки всех сообщений.
2) После добавления сообщений откройте и запустите главный файл: main_nessager.py и нажмите кнопку "зачистить почту" для анализа всех сообщений и обнаружения спама.

## Запуск модели отдельно:

Если вам нужно протестировать анализ почты отдельно, тогда сделайте следующее:

1) Создайте любой файл с расширением .py в репозитории src
2) Добавьте в него следующие импрорты библиотек:

     `from scr.main_messager import give_pred #Импорт главного метода предсказания результата`
3) Вызовете метод с определённым текстом:

   `result = give_pred(spam)`

Обратите внимание, что функция возвращает числовое значение, которое указывает на степень спама в сообщениях. Если значение превышает **0.35**, то сообщения является спамом, если меньше - обычный текст

## Пример использования(фото):

![img_3.png](img_3.png)

## Данные для работы модели:
Весь проект работает с помощью модели машинного обучения, созданного благодоря фреймворку **tensorflow**. Для анализа почты очень важны качественные и "чистые" данные, чтобы модель смогла их анализировать и делать будущее прогнозы. Сейчас мы разберём файл get_data.py, который получает, обрабатывает и делит данные на тренеровочные и тестовые - всё это нужно для стабильной и корректной работы модели. Рассмотрим код:

Сначала мы создаём, если нужно, папки, в которых будут хранятся данных для работы с текстом:

```
"""ОПРЕДЕЛЕНИЕ ДИРЕКТОРИЙ ДЛЯ СОХРАНЕНИЯ ДАННЫХ"""
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)
TRAIN_CSV = DATA_DIR / "train_data.csv"
TEST_CSV = DATA_DIR / "test_data.csv"
```

После мы получаем архив с датасетом **SMS Spam Collection** с сайта UCI Machine Learning Repository, в котором собрано большое количество сообщений для анализа.

```
UCI_SMS_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip"
```

Затем определяется метод который устанавливает архив с данными и сохраняет их в pandas таблицу:

```
def download_uci_sms() -> pd.DataFrame: #Получение и установка датасета с данными
    print("Скачивание датасета...")
    resp = requests.get(UCI_SMS_URL, timeout=60) # Подключение
    resp.raise_for_status()

    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf: 
        with zf.open("SMSSpamCollection") as f: #Скан файла
            lines = f.read().decode("utf-8", errors="ignore").splitlines() # Считывание
    labels, texts = [], []
    for line in lines:
        parts = line.split("\t", 1)
        if len(parts) == 2:
            labels.append(parts[0].strip())
            texts.append(parts[1].strip())

    df = pd.DataFrame({"text": texts, "label": labels}) # Добавление в таблицу
    return df
```


Определение метода загрузки данных в csv файл:

```
def load_data(csv_path: Path = TRAIN_CSV) -> pd.DataFrame:
    if csv_path.exists():
        df = pd.read_csv(csv_path)
    else:
        df = download_uci_sms()
        df["label"] = df["label"].map({"spam": 1, "ham": 0})
        df = df.dropna().drop_duplicates()
        df.to_csv(csv_path, index=False)
    if "text" not in df.columns or "label" not in df.columns:
        raise ValueError("CSV должен содержать колонки 'text' и 'label'")
    if df["label"].dtype == object:
        df["label"] = df["label"].map(lambda x: 1 if str(x).lower() == "spam" else 0)

    return df
```

Далее идёт очистка файлов:

```
"""ШАБЛОНЫ ДЛЯ ОЧИСТКИ ТЕКСТОВ"""
URL_RE = re.compile(r"https?://\S+|www\.\S+", flags=re.IGNORECASE)
EMAIL_RE = re.compile(r"\b[\w\.-]+@[\w\.-]+\.\w+\b")
HTML_RE = re.compile(r"<[^>]+>")
NONWORD_RE = re.compile(r"[^\w\s]", flags=re.UNICODE)
SPACES_RE = re.compile(r"\s+")
DIGIT_RE = re.compile(r"\d+")
RUS_STOP = {"и", "а", "но", "что", "как", "в", "на", "к", "до", "из", "у", "от",
            "для", "по", "при", "это", "я", "мы", "вы", "он", "она", "они", "с",
            "со", "так", "же", "то", "ли", "или", "не", "да"}
ENG_STOP = {"and", "or", "but", "the", "a", "an", "is", "are", "am", "to", "for",
            "of", "in", "on", "it", "this", "that", "i", "you", "we", "they", "he",
            "she", "not"}
            
"""МЕТОД ОЧИСТКИ ТЕКСТОВ ПО ШАБЛОНУ"""
def clean_text(text: str, language: str = "russian", remove_stopwords: bool = True) -> str:
    if pd.isna(text) or text is None:
        return ""
    text = str(text).lower()
    if 'http' in text:
        text = URL_RE.sub("[url]", text)
    if '@' in text:
        text = EMAIL_RE.sub("[email]", text)
    if '<' in text and '>' in text:
        text = HTML_RE.sub(" ", text)
    text = NONWORD_RE.sub(" ", text)
    text = SPACES_RE.sub(" ", text).strip()
    if remove_stopwords:
        stops = RUS_STOP if language == "russian" else ENG_STOP
        words = [w for w in text.split() if w not in stops]
        text = " ".join(words)

    return text
```

Получение списка "чистых" сообщений:
```
def clean_corpus(texts: List[str], language: str = "russian") -> List[str]:
    return [clean_text(t, language) for t in texts]
```

Векторизация текстов для упрощённого анализа:
```
def prepare_data(
        df: pd.DataFrame,
        test_size: float = 0.2,
        max_features: int = 5000,
        random_state: int = 42
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, TfidfVectorizer]:
    print("Очистка текстов...")
    cleaned = clean_corpus(df["text"].tolist())

    print("Векторизация TF-IDF...")
    vectorizer = TfidfVectorizer(
        max_features=max_features,
        ngram_range=(1, 2),
        lowercase=False
    )
    X = vectorizer.fit_transform(cleaned).toarray()
    y = df["label"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )
    print(f"Готово: X_train {X_train.shape}, X_test {X_test.shape}")
    return X_train, X_test, y_train, y_test, vectorizer
```

Создание векторизатора и сохранение в отдельном файле + сохранение данных:
```
def get_processed_data(
        force_download: bool = False,
        test_size: float = 0.2,
        max_features: int = 5000,
        save_vectorizer: bool = True
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    if force_download and TRAIN_CSV.exists():
        TRAIN_CSV.unlink()
    df = load_data(TRAIN_CSV)
    print(f"Загружено {len(df)} строк, спам: {df['label'].sum()}")

    X_train, X_test, y_train, y_test, vec = prepare_data(
        df,
        test_size=test_size,
        max_features=max_features
    )
    if save_vectorizer:
        vec_path = MODELS_DIR / "tfidf_vectorizer.pkl"
        joblib.dump(vec, vec_path)
        print(f"Векторизатор сохранён в {vec_path}")
    test_df = pd.DataFrame({
        "text": df["text"].iloc[y_test],
        "label": y_test
    })
    test_df.to_csv(TEST_CSV, index=False)

    return X_train, X_test, y_train, y_test
```

Метод для предсказания результата в виде числа от 0 до 1:
```
def predict_text(text: str, model, vectorizer_path: Path) -> float:
    vec = joblib.load(vectorizer_path)
    cleaned = clean_text(text)
    X = vec.transform([cleaned]).toarray()
    return model.predict(X)[0, 0]
```

Всё действия, описанные выше, описаны в файле **"get_data.py"**.

## Модель для анализа данных

Как было сказано ранее для создания модели, анализирующий почту была использована фреймворк **"tensorflow"**. Сейчас же мы подробнее разберём строение модели, описанное в файле module.py:

Все нужные импорты для работы модуля:

```
"""ИМПОРТ БИБЛИОТЕК"""
from scr import get_data #получение данный для модели ИИ
from scr.get_path_project import get_path # получение пути для сохранения модели
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense, Dropout

FULL_DATA = get_data.get_processed_data() #ПОЛУЧЕНИЕ ДАННЫХ
FULL_PATH = f"{get_path()}\\models\\basic_model.keras" #ПУТЬ ДЛЯ СОХРАНЕНИЯ МОДЕЛИ ИИ
```

Главный метод генерации модели:

```
def generate_basic_model(data): # Создание модели ИИ через слои(более детальный)
    global FULL_PATH
    X_train, x_test, y_train, y_test = data #Данные для обучения и теста
    """СОЗДАНИЕ 3-Х СЛОЙНОЙ МОДЕЛИ"""
    model = Sequential([
        Dense(64, activation='relu'), #Слой из 64 нейронов
        Dropout(0.1), # Слой выброса неактивных нейронов
        Dense(1, activation='sigmoid') # Слой, предсказывающий тип сообщения
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy']) # Настройка потерь и метрики
    history = model.fit(X_train, y_train, verbose=1, epochs=10, validation_data=(x_test, y_test)) # Обучение из 10 эпох
    save_model_keras(model, FULL_PATH) # Сохрание модели в репозиторий
    return (model, history) # 1 - модель, 2 - история обучения этой модели
```

Метод сохранения модели в репозиторий:
```
def save_model_keras(model, path): # Сохранение модели
    model.save(path)
```

Как мы видим: всё довольно просто. Для начала мы получаем данные, затем создаём модель из 3 слоёв, которую мы сохраним для быстрого анализа почты. 

Теперь рассмотрим метод получения модели и точности:

```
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
```

Метод **"get_result"** используется в модуле **main_messager.py** для быстрого получения модели.

## Графики потерь и точности модели во время обучения:

* Схема потерь и точности, сделанные с помощью модуля **scheme_learning.py**:

![scheme.png](scheme.png)

## Схема проекта:

![full_scheme.png](full_scheme.png)

## Преимущества:

* Актуальные данные для анализа
* Простая и точная модель для анализа текстов
* Высокая точность анализа
* Наличие простых и удобных приложений для проверки модели, которые имеют базы данных **sqlite3**
* Простое использование без приложений

## Лицензия
Этот проект распространяется под лицензией MIT.