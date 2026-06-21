"""ИМПРОРТ НУЖНЫХ БИБЛИОТЕК ДЛЯ РАБОТЫ С СООБЩЕНИЯМИ"""
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QTextEdit, QLabel, QHBoxLayout, QVBoxLayout, QLineEdit, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import sqlite3
from get_path_project import get_path
from playsound3 import playsound #Использование звуков




class Window_Edit_Texts(QWidget): #Главный класс приложения, наследует методы QWidget
    def __init__(self): # Базовая настройка
        super().__init__()
        self.setWindowTitle('RAVEN: Добавление сообщений в базу данных')
        self.setFixedSize(600,350)
        self.setWindowIcon(QIcon(f'{get_path()}\\image\\message.png'))
        self.create_db()
        self.set_style()
        self.initUI()
    def initUI(self): # Настройка строения приложения в целом
        #Главных холст всех мини холстов
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        #Первый холст(текст)
        self.text_line = QTextEdit()
        self.text_line.setPlaceholderText('Введите текст сообщения:')
        main_layout.addWidget(self.text_line)

        #Второй холст(отправитель)
        layout_service = QHBoxLayout()

        self.service_label = QLabel('Введите отправителя сообщения: ')
        self.service_line = QLineEdit()
        self.service_line.setPlaceholderText('Отправитель')

        layout_service.addWidget(self.service_label)
        layout_service.addWidget(self.service_line)
        main_layout.addLayout(layout_service)

        #3 холст c кнопками
        self.button_add = QPushButton('Добавить сообщение')
        self.button_add.clicked.connect(self.add_texts)
        self.button_add.setFixedSize(578, 30)
        main_layout.addWidget(self.button_add)

        layout_del = QHBoxLayout()

        self.button_del_lust = QPushButton('Удалить последний')
        self.button_del_lust.clicked.connect(self.del_lust_texts)
        self.button_del_lust.setFixedSize(289, 18)
        main_layout.addWidget(self.button_del_lust)

        self.button_del_all = QPushButton('Удалить все записи')
        self.button_del_all.clicked.connect(self.del_all_texts)
        self.button_del_all.setFixedSize(285, 18)
        main_layout.addWidget(self.button_del_all)

        layout_del.addWidget(self.button_del_lust)
        layout_del.addWidget(self.button_del_all)
        main_layout.addLayout(layout_del)

        layout_leave = QHBoxLayout()
        layout_leave.setAlignment(Qt.AlignHCenter)
        self.button_leave = QPushButton('Выйти')
        self.button_leave.setFixedSize(548, 18)
        self.button_leave.clicked.connect(self.close_message)
        layout_leave.addWidget(self.button_leave)
        main_layout.addLayout(layout_leave)


    def add_texts(self): #Добавление текста в базу данных
        if self.text_line.toPlainText().strip() and self.service_line.text().strip():
            print((self.service_line.text().strip(), ))
            self.cursor_block.execute("""SELECT service_spam FROM spammers""")
            if (str(self.service_line.text().strip()), ) in self.cursor_block.fetchall():
                m = QMessageBox()
                m.setWindowTitle('Внимание!')
                m.setIcon(QMessageBox.Warning)
                m.setText('Пользователь не может отправлять сообщения: он "под прицелом"')
                m.show()
                m.exec_()
            else:
                playsound(f"{get_path()}\\sound\\complite_something.mp3")
                text = self.text_line.toPlainText().strip()
                service = self.service_line.text().strip()

                self.cursor_texts.execute("INSERT INTO texts (text, service) VALUES (?, ?)", (text, service))
                self.connect_texts.commit()

                self.text_line.clear()
                self.service_line.clear()

        else:
            m = QMessageBox()
            m.setWindowTitle('Внимание!')
            m.setIcon(QMessageBox.Warning)
            m.setText('Введите текст и отправителя!')
            m.show()
            m.exec_()

    def del_lust_texts(self): #Удаление последней записи из базы данных
        self.cursor_texts.execute("""SELECT * FROM texts""")
        all_data = self.cursor_texts.fetchall()
        if all_data:
            playsound(f"{get_path()}\\sound\\click.mp3")
            lust_id = all_data[-1][0] #получение последнего элемента id
            self.cursor_texts.execute("""DELETE FROM texts WHERE id=?""", (lust_id,))
            self.connect_texts.commit()
        else:
            m = QMessageBox()
            m.setWindowTitle('Внимание!')
            m.setIcon(QMessageBox.Warning)
            m.setText('В базе данных нет сообщений!')
            m.show()
            m.exec_()

    def del_all_texts(self): #Удаление всех записей из базы данных
        self.cursor_texts.execute("""SELECT * FROM texts""")
        all_data = self.cursor_texts.fetchall()
        if all_data:
            playsound(f"{get_path()}\\sound\\click.mp3")
            self.cursor_texts.execute("""DELETE FROM texts""")
            self.connect_texts.commit()
        else:
            m = QMessageBox()
            m.setWindowTitle('Внимание!')
            m.setIcon(QMessageBox.Warning)
            m.setText('В базе данных нет сообщений!')
            m.show()
            m.exec_()

    def close_message(self): # Выход
        sys.exit()

    def set_style(self): # "Обложка" приложения
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
        }
        QPushButton {
            background-color: #CD5C5C;
            border: 0.1px solid #FFFAFA;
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
        QTextEdit {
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
        """)


    def create_db(self): # Базовая настройка базы данных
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

        self.connect_block = sqlite3.connect(f'{get_path()}\\basedata\\block_spammers.db')
        self.cursor_block = self.connect_block.cursor()
        self.cursor_block.execute(
            """
            CREATE TABLE IF NOT EXISTS spammers (
            id INTEGER PRIMARY KEY,
            service_spam TEXT
            )
            """
        )
        self.connect_block.commit()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Window_Edit_Texts()
    w.show()
    sys.exit(app.exec_())
