import re
from pathlib import Path
from typing import Tuple, List, Optional
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
import requests
import zipfile
import io
import joblib


BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)
TRAIN_CSV = DATA_DIR / "train_data.csv"
TEST_CSV = DATA_DIR / "test_data.csv"

# Юрл для скачивания датасета
UCI_SMS_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip"


def download_uci_sms() -> pd.DataFrame:
    print("Скачивание датасета...")
    resp = requests.get(UCI_SMS_URL, timeout=60)
    resp.raise_for_status()

    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        with zf.open("SMSSpamCollection") as f:
            lines = f.read().decode("utf-8", errors="ignore").splitlines()
    labels, texts = [], []
    for line in lines:
        parts = line.split("\t", 1)
        if len(parts) == 2:
            labels.append(parts[0].strip())
            texts.append(parts[1].strip())

    df = pd.DataFrame({"text": texts, "label": labels})
    return df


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


def clean_corpus(texts: List[str], language: str = "russian") -> List[str]:
    return [clean_text(t, language) for t in texts]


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


def predict_text(text: str, model, vectorizer_path: Path) -> float:
    vec = joblib.load(vectorizer_path)
    cleaned = clean_text(text)
    X = vec.transform([cleaned]).toarray()
    return model.predict(X)[0, 0]