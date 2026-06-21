from scr.main_messager import give_pred
import pytest


spam_templates = [
    "СРОЧНО!!! Вы выиграли!!! 💰💰💰 Нажмите сюда!!! https://www.yandex.ru/search/?text=%D1%81%D0%BF%D0%B0%D0%BC&lr=8&search_source=chromentp_desktop✨",
    "Успейте получить ПОДАРОК!!! 🎉🎁 Невероятные скидки!!! 🔥🔥🔥 <a href='http://limited-edition.store/shop'>Купить</a>",
    "ШОК!!! 😱😱😱 Невиданная возможность!!! prosto6489_@gmail.com 💯💯💯",
    "ВАЖНО!!! 🚨🚨🚨 Ваш шанс изменить жизнь!!! 🚀🚀🚀 <a href='http://limited-edition.store/shop'>Купить</a>",
    "ТОЛЬКО СЕГОДНЯ!!! 🤩🤩🤩 Лучшее предложение здесь: <a href='http://limited-edition.store/shop'>Купить</a>!!! 🥳🥳🥳",
    "Перейдите по ссылке, чтобы получить награду! [https://www.yandex.ru/search/?text=%D1%81%D0%BF%D0%B0%D0%BC&lr=8&search_source=chromentp_desktop]",
    "Эксклюзивное предложение только для вас! Узнайте больше: [https://www.yandex.ru/search/?text=%D1%81%D0%BF%D0%B0%D0%BC&lr=8&search_source=chromentp_desktop]",
    "Ваш аккаунт под угрозой! Подтвердите данные здесь: [https://www.yandex.ru/search/?text=%D1%81%D0%BF%D0%B0%D0%BC&lr=8&search_source=chromentp_desktop]",
    "Секретный метод заработка! Не упустите шанс: [https://www.yandex.ru/search/?text=%D1%81%D0%BF%D0%B0%D0%BC&lr=8&search_source=chromentp_desktop]",
    "Бесплатный розыгрыш! Участвуйте прямо сейчас: [https://www.yandex.ru/search/?text=%D1%81%D0%BF%D0%B0%D0%BC&lr=8&search_source=chromentp_desktop]",
    "Здравствуйте! Есть предложение, которое вас заинтересует. Напишите сюда: example@gmail.com",
    "Не пропустите выгодную сделку по почте lie122@mail.ru!".upper(),
    "Вас ждет приятный сюрприз 🤩🤩🤩!!! Все призы тут: prosto6489_@gmail.com",
    "Отличная новость для вас 🤩🤩🤩! Скорее узнайте по ней по почте ne_zaxodi_1_1_3@gmail.com",
    "Приглашаем вас ознакомиться с нашим новым продуктом: lie122@gmail.com!."
    "⏳ Успейте купить! ⏳ Ограниченная партия товаров! 🔥 Не пропустите!!! 🛍️ <a href='http://limited-edition.store/shop'>Купить</a>!",
    "💡 Сократите расходы на коммунальные услуги! 💸 Значительная экономия + комфорт! 🏠 <a href='http://save-energy.tips/home'>Экономить</a>!",
    "👩‍⚕️ Получите медицинскую консультацию онлайн бесплатно! 🩺 Быстро и удобно! ✅ <a href='http://online-doctor.health/consult'>Консультация</a>!",
    "🚀 Инвестируйте в криптовалюту и станьте богатым! 🌕 Луна ждет! 🌖 📈 <a href='http://crypto-riches.finance/invest'>Инвестировать</a>!",
    "🕵️ Анонимный доступ в Интернет! 🔒 Полная свобода! 🚀 <a href='http://anonymous-surfing.net/go'>Начать</a>!",
    "🌟 Специальное предложение для постоянных клиентов! ✨ Только для вас! 💖 <a href='http://loyal-customer.deals/exclusive'>Узнать</a>!",
    "📚 Как быстро выучить иностранный язык? 🗣️ Методика, которая работает! 💯 <a href='http://language-mastery.courses/learn'>Изучить</a>!",
    "🎁 Подарок за регистрацию! 🎁 Невероятный сюрприз! 🌟 <a href='http://gift-registration.com/signup'>Получить</a>!",
    "🧐 Мы знаем, что вам нужно! 😉 Угадайте что? 🤔 <a href='http://personalized-offers.com/discover'>Узнайте</a>!",
    "💯 Не упустите свой шанс!!! 💯 Это изменит вашу жизнь!!! 🚀 <a href='http://life-changing-opportunity.biz/now'>Действовать</a>!"
]

not_spam = [
    "Привет! Как дела?",
    "Привет, как твой день?",
    "Здорово! На связи.",
    "Увидимся завтра в 10 утра?",
    "Напомню, встреча назначена на вторник.",
    "Когда тебе удобно созвониться?",
    "Отчет готов, можешь посмотреть сегодня?",
    "Информация обновлена, проверь.",
    "Можешь помочь с этой задачей?",
    "Забыл кошелек, можешь привезти?",
    "Купи, пожалуйста, хлеб по пути домой.",
    "Приезжай в гости на выходных!",
    "Как прошел твой день?",
    "Успел на поезд?",
    "Отличная новость, у нас получилось!",
    "Прогноз погоды на завтра: солнечно. ☀️",
    "Как закончишь, дай знать. 😉",
    "Мне пришел твой подарок, спасибо!!!",
    "Я уже выезжаю. 🚀",
    "Есть свободное время для звонка?",
    "Напомни, когда у тебя день рождения???"
]

@pytest.mark.parametrize("spam", spam_templates)
def test_spam(spam):
    assert give_pred(spam) > 0.35

@pytest.mark.parametrize("not_spam", not_spam)
def test_not_spam(not_spam):
    assert give_pred(not_spam) < 0.35