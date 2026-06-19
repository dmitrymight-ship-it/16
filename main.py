import sounddevice as sd
import random
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["погода", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}
points = 0
errors = 0
max_errors = 3
duration = 5  # секунды записи
sample_rate = 44100
print("Добро пожаловать в игру 'Говори правильно'👋")
print("Сейчас вам предстоит выбрать один из трех уровней сложности (easy,medium,hard)📊")
level = input('>>>').strip().lower()
while level not in words_by_level:
    print('Такого уровня несуществует🤷‍♂️!Попробуйте снова.')
    level = input('>>>').strip().lower()
words_list = words_by_level[level]
random.shuffle(words_list)
for word in words_list:
    print(f'Ваше слово {word}📜')
    print("🎙️Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём🎧...")
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        text = recognizer.recognize_google(audio, language="en-US").lower()
        print("Ты сказал:", text)
        translator = Translator()
        translated = translator.translate(word,src = 'ru', dest='en').text.lower()  # здесь 'en' — это английский
        print("🌍 Перевод:", translated)
        if text == translated:
            points += 1
            print(f'Вы ответили правильно!Ваше количество баллов {points}')
        else:
            errors += 1
            print(f'Вы ответили неправильно!Ваше количество ошибок {errors}')
        if errors >= max_errors:
            print('Игра окончена!💀')
            if points == 3 or errors == 3:
                i = input('Тебе понравилась наша игра?')
                if i == 'Да' or i == 'да' or i == 'ДА':
                    print('Мы счастливы!')
                if i == 'Нет' or i == 'нет' or i == 'НЕТ':
                    print('😕')
                q = input('Опишите подробно что вам непонравилось:')
                print('Спасибо мы учтем!')
            break  
    except sr.UnknownValueError:
        errors += 1
        print(f"😕 Не удалось распознать речь. Ошибок: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Игра окончена. Ты допустил 3 ошибки.")
            break
    except sr.RequestError as e:
        print(f"❗ Ошибка сервиса: {e}")
        break

