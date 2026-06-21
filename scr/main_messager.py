"""ИМПРОРТ НУЖНЫХ БИБЛИОТЕК ДЛЯ РАБОТЫ С СООБЩЕНИЯМИ"""
from playsound3 import playsound
from scr.module import get_result
from scr.get_data import predict_text
from scr.get_path_project import get_path
from PyQt5.QtWidgets import QWidget, QApplication, QLabel, QHBoxLayout, QVBoxLayout, QLineEdit, QMessageBox, QCheckBox, QPushButton, QListWidget, QListWidgetItem
from PyQt5.QtGui import QIcon
import sys
import sqlite3

#Данные для анализа почты
VEC = f"{get_path()}\\models\\tfidf_vectorizer.pkl"
MODEL = get_result()[1]


#Функция для возрата результата сканирования
def give_pred(text):
    global VEC, MODEL
    return predict_text(text, MODEL, VEC)

class Main_Window(QWidget): #Главное приложение
    def __init__(self): #Настройка
        super().__init__()
        self.create_db()
        self.setWindowTitle('RAVEN: SPAM`S DIES HERE')
        self.setWindowIcon(QIcon(f'{get_path()}\\image\\raven_log.png'))
        self.setFixedSize(350, 550)

        self.cursor.execute("""SELECT * FROM spammers""")
        self.full = self.cursor.fetchall()
        self.cursor.execute("""SELECT (id) FROM spammers""")
        self.count = [i[0] for i in self.cursor.fetchall()]
        self.initUI()
    def initUI(self): # Добавелние виджетов и макетов
        #Главных холст всех виджетов
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        #Кнока зачистки посты
        self.search_spam_button = QPushButton('Зачистить почту')
        self.search_spam_button.clicked.connect(self.delete_message)
        self.search_spam_button.setStyleSheet("""
            background-color: #CD5C5C;
            border: 0.1px solid #FFFAFA;
            color: #FFFAFA;
            font-family: Constantia;
            font-weight: bold italic;
            font-size: 14px;
        """)
        main_layout.addWidget(self.search_spam_button)

        layout_add_spammer = QHBoxLayout()

        # Холст с добавлением спамеров
        self.line_spammer = QLineEdit()
        self.line_spammer.setPlaceholderText('Добавить компанию...')
        self.line_spammer.setFixedSize(280,20)

        self.button_add_spammer = QPushButton('➕')
        self.button_add_spammer.setStyleSheet("""
            background-color: #CD5C5C;
            border: 0.1px solid #FFFAFA;
            color: #FFFAFA;
            font-family: Constantia;
            font-weight: bold italic;
            font-size: 14px;
        """)
        self.button_add_spammer.clicked.connect(self.add_spammer)

        layout_add_spammer.addWidget(self.line_spammer)
        layout_add_spammer.addWidget(self.button_add_spammer)
        main_layout.addLayout(layout_add_spammer)

        layout_trash = QHBoxLayout()
        self.label_imposters = QLabel('Под прицелом:')
        layout_trash.addWidget(self.label_imposters)

        self.button_clear_basedate = QPushButton()
        self.button_clear_basedate.setIcon(QIcon(f'{get_path()}\\image\\trash.png'))
        self.button_clear_basedate.clicked.connect(self.clear_db)
        self.button_clear_basedate.setFixedSize(30,30)
        layout_trash.addWidget(self.button_clear_basedate)

        main_layout.addLayout(layout_trash)

        self.list_imposters = QListWidget()
        self.make_full_list_imposter()

        main_layout.addWidget(self.list_imposters)

        layout_auto = QHBoxLayout()

        self.label_auto = QLabel('Авто-прицел: ')
        layout_auto.addWidget(self.label_auto)

        self.chech_auto = QCheckBox() # Автомотическое добавление спамеров в "под прицелом" после анализа почты
        self.chech_auto.setFixedSize(30,30)
        layout_auto.addWidget(self.chech_auto)

        main_layout.addLayout(layout_auto)

        self.set_style()

    def make_full_list_imposter(self): # Главная функция для показа спамеров
        self.cursor.execute("""SELECT * FROM spammers""")
        self.full = self.cursor.fetchall()
        self.cursor.execute("""SELECT (id) FROM spammers""")
        self.count = [i[0] for i in self.cursor.fetchall()]
        for i in self.count:
            self.item = QListWidgetItem()
            self.item_widget = QWidget()
            self.line_text = QLabel(f"{self.full[i-1][1]}")
            self.line_push_button = QPushButton("✖️")
            self.line_push_button.setFixedSize(30,30)
            self.line_push_button.setObjectName(str(i))
            self.line_push_button.clicked.connect(self.delete_imposter)
            self.item_layout = QHBoxLayout()
            self.item_layout.addWidget(self.line_text)
            self.item_layout.addWidget(self.line_push_button)
            self.item_widget.setLayout(self.item_layout)
            self.item.setSizeHint(self.item_widget.sizeHint())
            self.list_imposters.addItem(self.item)
            self.list_imposters.setItemWidget(self.item, self.item_widget)

    def delete_imposter(self): #Удаление спамера из базы данных
        sender = self.sender()
        name = self.findChild(QPushButton, sender.objectName()).objectName()
        print(name)
        self.list_imposters.setCurrentRow(int(name)-1)
        self.cursor.execute("""DELETE FROM spammers WHERE id=?""", (int(name),))
        self.connect.commit()
        self.return_primary_key()
        current_row = self.list_imposters.currentRow()
        print('ROW:',current_row)
        self.list_imposters.takeItem(current_row)
        self.list_imposters.setCurrentRow(-1)
        self.list_imposters.clear()
        self.make_full_list_imposter()

    def add_spammer(self): #Добавление спамера в базу данных
        if self.line_spammer.text().strip():
            playsound(f"{get_path()}\\sound\\click.mp3")
            self.cursor.execute("""SELECT (service_spam) FROM spammers""")
            if (f'{self.line_spammer.text().strip()}',) in self.cursor.fetchall():
                m = QMessageBox()
                m.setWindowIcon(QIcon(f'{get_path()}\\image\\raven_log.png'))
                m.setIcon(QMessageBox.Warning)
                m.setWindowTitle('RAVEN: Предупреждение!')
                m.setText('Компания уже добавлена в базу данных!')
                m.show()
                m.exec_()
            else:
                self.cursor.execute("""INSERT INTO spammers (service_spam) VALUES (?)""",
                                    (str(self.line_spammer.text().strip()),))
                self.connect.commit()
                self.list_imposters.clear()
                self.make_full_list_imposter()
        else:
            m = QMessageBox()
            m.setWindowIcon(QIcon(f'{get_path()}\\image\\raven_log.png'))
            m.setIcon(QMessageBox.Warning)
            m.setWindowTitle('RAVEN: Предупреждение')
            m.setText('Введите название компании!')
            m.show()
            m.exec_()

    def create_db(self): #Создание и настройка баз данных
        self.connect = sqlite3.connect(f'{get_path()}\\basedata\\block_spammers.db')
        self.cursor = self.connect.cursor()

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS spammers (
            id INTEGER PRIMARY KEY,
            service_spam TEXT
            )
            """
        )
        self.connect.commit()

        self.connect_texts = sqlite3.connect(f'{get_path()}\\basedata\\full_texts.db')
        self.cursor_texts = self.connect_texts.cursor()
        self.cursor_texts.execute(
            """
            CREATE TABLE IF NOT EXISTS texts (
            id INTEGER PRIMARY KEY,
            service TEXT,
            text TEXT
            )
            """
        )
        self.connect_texts.commit()

    def return_primary_key(self): #Перенастройка индексов для базы данных block_spammers.db
        self.cursor.execute("""SELECT * FROM spammers""")
        all = self.cursor.fetchall()
        new_id = [(i, all[i - 1][0]) for i in range(1, len(all) + 1)]
        print(new_id)
        self.cursor.executemany("""UPDATE spammers SET id=? WHERE id=?""", (new_id))
        self.connect.commit()

    def return_primary_key_2(self): #Перенастройка индексов для базы данных full_texts.db
        self.cursor_texts.execute("""SELECT * FROM texts""")
        all = self.cursor_texts.fetchall()
        new_id = [(i, all[i - 1][0]) for i in range(1, len(all) + 1)]
        self.cursor_texts.executemany("""UPDATE texts SET id=? WHERE id=?""", (new_id))
        self.connect_texts.commit()

    def delete_message(self): #Удаление сообщений людей "под прицелом" и анализ почты
        self.cursor_texts.execute("""SELECT * FROM texts""")
        if self.cursor_texts.fetchall():
            can_remake_keys = False
            list_spammer = []

            self.cursor.execute("""SELECT (service_spam) FROM spammers""")
            all_spammers = self.cursor.fetchall()
            self.cursor_texts.execute("""SELECT (service) FROM texts""")
            all_service = self.cursor_texts.fetchall()
            for i in all_spammers:
                if i in all_service:
                    can_remake_keys = True
                    self.cursor_texts.execute("""DELETE FROM texts WHERE service=?""", (str(i[0]),))
                    self.connect_texts.commit()

            if can_remake_keys:
                self.return_primary_key_2()

            self.cursor_texts.execute("""SELECT * FROM texts""")
            all_text = self.cursor_texts.fetchall()
            for i in all_text:
                if give_pred(str(i[2])) > 0.35:
                    list_spammer.append(i[1])
                    self.cursor_texts.execute("""DELETE FROM texts WHERE text=?""", (str(i[2]),))
                    self.connect_texts.commit()

                if self.chech_auto.isChecked():
                    if set(list_spammer):
                        self.cursor.execute("""SELECT (service_spam) FROM spammers""")
                        all_spammers = self.cursor.fetchall()
                        print(all_spammers)
                        print(set(list_spammer))
                        for spammer in set(list_spammer):
                            if (str(spammer),) not in all_spammers:
                                self.cursor.execute("""INSERT INTO spammers (service_spam) VALUES (?)""", (str(spammer),))
                                self.connect.commit()
                    self.list_imposters.clear()
                    self.make_full_list_imposter()


            self.return_primary_key_2()
            playsound(f"{get_path()}\\sound\\complite_something.mp3")
        else:
            m = QMessageBox()
            m.setWindowIcon(QIcon(f'{get_path()}\\image\\raven_log.png'))
            m.setIcon(QMessageBox.Warning)
            m.setWindowTitle('RAVEN: Предупреждение')
            m.setText('Ваш ящик пуст')
            m.show()
            m.exec_()

    def clear_db(self): #Полная очистка списка спамеров
        playsound(f"{get_path()}\\sound\\complite_something.mp3")
        self.cursor.execute("""DELETE FROM spammers""")
        self.connect.commit()
        self.list_imposters.clear()

    def set_style(self): # "Обложка" приложения
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
        }
        QPushButton {
            background-color: transparent;
            border-color: transparent;
            color: #FFFAFA;
            font-family: Constantia;
            font-weight: bold italic;
            font-size: 14px;
        }
        QLineEdit {
            border: 2px solid #CD5C5C;
            color: #FFFAFA;
            font-family: Constantia;
            font-weight: bold italic;
            font-size: 12px;
        }
        QLabel {
            border: 0.1px solid #FFFAFA;
            color: #FFFAFA;
            font-family: Constantia;
            font-weight: italic;
            font-size: 14px;
        }
        QCheckBox::indicator {
            width: 20px;
            height: 20px;
            border: 2px solid black;
            border-radius: 3px;
            background-color: #CD5C5C;
        }
        QCheckBox::indicator:checked {
            width: 20px;
            height: 20px;
            border: 2px solid black;
            border-radius: 3px;
            background-color: #006400;
        }
        """)


if __name__ == '__main__': # Организационный запуск
    app = QApplication(sys.argv)
    w = Main_Window()
    w.show()
    sys.exit(app.exec_())
