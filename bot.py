#Подключаю модуль для работы с ТГ
import telebot;
#Подключаю модуль для работы с папками
import os;
#Подключаю модуль для возможности паузы
import time;
#Подключаю модуль, который может запустить отдельный поток программы
import threading;
#Инициализирую бота, указывая его секретный токен

bot = telebot.TeleBot('8214793821:AAEKSUlFsvTVUFtn_cNEI4FwbYNq_lEtegs');

#Считываю в массив user_list список пользователей из файла
with open("user_list_file.txt", "r", encoding="utf-8") as user_list_file:
    user_list = user_list_file.readlines()

#Открываю файл с пользователями на запись
user_list_file = open("user_list_file.txt", "a", encoding="utf-8")
#Открываю папку с учебными материалами
os.makedirs("pictures", exist_ok=True)

#Событие на получение сообщения
@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    #Создаю временную переменную для сравнения (чтобы строка сравнивалась со строкой)
    user_id = str(message.from_user.id) + "\n"
    #Условие, есть ли такой пользователь в списке пользователей
    if user_id in user_list:
        #Если есть, просто отвечаем, что он уже есть
        bot.send_message(message.from_user.id, "Спасибо, вы уже в списке наших пользователей")        
    else:
        #Если нет, дописываю айди пользователя в файл
        user_list_file.write(str(message.from_user.id) + "\n")
        #И отвечаю пользователю
        bot.send_message(message.from_user.id, "Спасибо, добавил вас в список пользователей. Вы получите учебный материал, как только он будет отправлен администратором.")

#Функция ожидания появления картинок
def wait_for_picture():
    #Бесконечный цикл проверки новых учебных материалов
    while True:
        #Получаем список файлов в папке (в массив)
        pictures = os.listdir("pictures") 
        #Перебираем массив по одному
        for picture in pictures:
            #Перебираем пользователей по одному
            for uid in user_list:
                #Открываем картинку в режиме чтения
                picture_to_send = open("pictures/" + picture, "rb")
                #Отправляем картинку пользователю
                bot.send_document(uid, picture_to_send)
                #Закрываем ссылку на картинку
                picture_to_send.close()
                os.remove("pictures/" + picture)
        #Делаем паузу в 10 секунд
        time.sleep(10)


threading.Thread(target=wait_for_picture, daemon=True).start()

#Начинаю бесконечно слушать новые сообщения
bot.polling(none_stop=True, interval=0)

#Закрываю файл, который был открыт на запись
user_list_file.close()