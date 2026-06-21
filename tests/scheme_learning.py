import matplotlib.pyplot as plt
from scr import module


history_learn, acc = module.get_result_scheme()

def show_result(history_learn, acc, save_scheme=False): # Функция визуализации значений

    plt.style.use('Solarize_Light2')
    val_loss, loss = history_learn.history['val_loss'], history_learn.history['loss']  # Получение потерь
    accuracy = history_learn.history['accuracy']

    # Демонстрация потерь basic_model
    plt.figure(1, (6, 5))
    plt.title('График точности и потерь basic_model')
    plt.plot(val_loss, color='red', label=f'Val Loss({round(val_loss[-1], 3)})')
    plt.plot(loss, color='blue', label=f'Train Loss({round(loss[-1], 3)})')
    plt.xlabel('Epochs')
    plt.ylabel('Loss')
    plt.grid(True)
    plt.legend()

    if save_scheme:
        plt.savefig('scheme_tests_model/test_model_loss.png')

    # Демонстрация точности basic_model
    plt.figure(2, (6, 5))
    plt.title('График точности и потерь basic_model')
    plt.plot(history_learn.history['val_accuracy'], color='red', label=f'Val accuracy({round(acc * 100, 2)})')
    plt.plot(history_learn.history['accuracy'], color='blue', label=f'Train accuracy({round(accuracy[-1], 4)})')
    plt.xlabel('Epochs')
    plt.ylabel('Accuracy')
    plt.grid(True)
    plt.legend()

    if save_scheme:
        plt.savefig('scheme_tests_model/test_model_acc.png')

    # Визуализация результатов
    plt.show()


show_result(history_learn, acc)
