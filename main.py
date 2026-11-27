import cv2
import string
import tkinter as tk
import speech_recognition as sr
import firebase_admin
import os

from num2words import num2words
from PIL import Image, ImageTk
from nltk import sent_tokenize, word_tokenize
from zemberek import *
from firebase_admin import credentials, firestore
from tkinter import filedialog, messagebox
from sozlukler import word_dict, number_dict, letter_dict




oynatma_devam = True

morpology = TurkishMorphology.create_with_defaults()

translator = str.maketrans('', '', string.punctuation)

# firebase_key = r"C:/Users/al-pe\Downloads/podcastdonusturme-firebase-adminsdk-wb5tb-7c41898d17.json"

# cred = credentials.Certificate(firebase_key)
# firebase_admin.initialize_app(cred)

# db = firestore.client()

# records_ref = db.collection("records")

local_records = {}


def KayitTanima():
    file_name = input("Dosya İsmini Giriniz(.wav formatında): ")

    while True:
        if file_name.split(".")[1] != "wav":
            print("Dosya Formatı Hatalı!!")
            file_name = input("Dosya İsmini Giriniz(.wav formatında): ")
        else:
            # Kaynak olarak kullanılacak ses dosyasının yolu
            file_path = f"C:\\Users\\al-pe\\Documents\\Ses Kayıtları\\{file_name}"
            break

    return file_name


def SpeechRecognition(filePath):
    # Google ASR motorunu kullanacak şekilde bir tanımlayıcı oluşturun
    recognizer = sr.Recognizer()

    # Kaynak olarak kullanılacak ses dosyasının yolu
    # file_path = f"C:\\Users\\al-pe\\Documents\\Ses Kayıtları\\{file_name}"  # Ses dosyasının yolunu değiştirin

    print("Dosya Yolu:", filePath)
    # Ses dosyasını okuyun
    with sr.AudioFile(filePath) as source:
        audio_data = recognizer.record(source)  # Ses dosyasından sesi oku
        try:
            # Türkçe dil desteği için "language" parametresini "tr-TR" olarak ayarlayın
            print("\nSes Yazıya Dönüşütürülüyor...")
            record = recognizer.recognize_google(audio_data, language="tr-TR")
            print("Google ASR tarafından algılanan metin: " + recognizer.recognize_google(audio_data, language="tr-TR"))
        except sr.UnknownValueError:
            print("Google ASR anlayamadı.")
        except sr.RequestError as e:
            print("Google ASR servisine ulaşılamadı; {0}".format(e))

    return record


# ---  ORIGINAL FIREBASE FUNCTIONS (COMMENT LINE) ---
# def SelectFile():
#     filePath = filedialog.askopenfilename(title="WAV Dosyası Seç", filetypes=(("WAV Dosyaları", "*.wav"),))
#     fileName = os.path.basename(filePath)
#     fileName = fileName.split(".")[0]
#     ExistRecordDatas(filePath, fileName)


# def GetFirestoreData():
#     documents = records_ref.get()
#     data_textbox.delete(0, tk.END)
#     for doc in documents:
#         if doc.get('recordName') != "empty":
#             data_textbox.insert(tk.END, f"{doc.get('recordName')}")


# def OnRecordNameClick(event):
#     clicked_item = event.widget.get(tk.ACTIVE)
#     print("Tıklanan öğe:", clicked_item)
#     records = records_ref.get()
#     for record in records:
#         if record.get("recordName") == clicked_item:
#             recordData = record.get('recordText')
#     if clicked_item != "":
#         WordAnalysis(recordData)


# def ExistRecordDatas(filePath, fileName):
#     records = records_ref.get()
#     isMatching = False
#     for record in records:
#         record_name = record.get('recordName')
#         if fileName == record_name:
#             messagebox.showwarning("Uyarı", "Yüklediğiniz kayıt sistemde mevcut.")
#             recordData = record.get('recordText')
#             WordAnalysis(recordData)
#             isMatching = True
#             break
#     for record in records:
#         if (isMatching == False):
#             recordData = SpeechRecognition(filePath)
#             print("\nKaydınız Sisteme Yükleniyor...")
#             records_ref.add({
#                 'recordName': fileName,
#                 'recordText': recordData
#             })
#             print("Yükleme İşlemi Tamamlandı")
#             GetFirestoreData()
#             break


def SelectFile():
    filePath = filedialog.askopenfilename(title="WAV Dosyası Seç", filetypes=(("WAV Dosyaları", "*.wav"),))
    if not filePath:
        return
    fileName = os.path.splitext(os.path.basename(filePath))[0]
    ExistRecordDatas(filePath, fileName)


def OnRecordNameClick(event):
    clicked_item = event.widget.get(tk.ACTIVE)
    print("Tıklanan öğe:", clicked_item)
    if clicked_item in local_records:
        WordAnalysis(local_records[clicked_item])


def ExistRecordDatas(filePath, fileName):
    if fileName in local_records:
        messagebox.showwarning("Uyarı", "Yüklediğiniz kayıt sistemde mevcut.")
        WordAnalysis(local_records[fileName])
    else:
        recordData = SpeechRecognition(filePath)
        if recordData:
            local_records[fileName] = recordData
            data_textbox.insert(tk.END, fileName)
            WordAnalysis(recordData)

def WordAnalysis(recordData):
    print("Analiz Ediliyor...")
    for sentence in sent_tokenize(recordData):
        sentence = sentence.lower().translate(translator)
        print("Cümle:", sentence, f"\n-------{len(sentence) * '-'}")
        for word in word_tokenize(sentence):
            count = 0
            for morp in morpology.analyze(word):
                analiz = morpology.analyze(word)
                if analiz.analysis_results:
                    if len(analiz.analysis_results) > 1:
                        if count == 1:
                            break
                        PlayVideo(analiz)
                        count += 1
                    else:
                        PlayVideo(analiz)
                    print("")


def PlayVideo(analiz):
    global oynatma_devam
    # Verilen record içindeki kelimeleri ayıkla
    word = analiz.analysis_results[0].item.lemma.lower()
    print("-\tKelime:", word)

    if word in word_dict:
        video_path = word_dict[word]
        video = cv2.VideoCapture(video_path)
        if not video.isOpened():
            print(f"Hata: {word} videosu açılamadı.")

        while oynatma_devam:
            ret, frame = video.read()
            if not ret:
                break

            frame = cv2.resize(frame, None, fx=1.85, fy=1.85)

            # Pencerenin içeriğini temizle
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            img = ImageTk.PhotoImage(image=img)
            label.config(text=word)
            panel.img = img
            panel.config(image=img)
            panel.update()

            if cv2.waitKey(15) & 0xFF == ord('q'):
                break
    else:
        if word.isdigit():
            r_num = word
            r_num = num2words(r_num)
            translation = r_num
            translation = translation.replace('-', ' ')
            print("\tYeni:", translation)
            translator = str.maketrans('', '', string.punctuation)
            translation = translation.translate(translator)
            translation = translation.split()
            print("\t", translation)
            for number in translation:
                if number in number_dict:
                    video_path = number_dict[number]
                    video = cv2.VideoCapture(video_path)
                    if not video.isOpened():
                        print(f"Hata: {number} videosu açılamadı.")

                    while oynatma_devam:
                        ret, frame = video.read()
                        if not ret:
                            break

                        frame = cv2.resize(frame, None, fx=0.75, fy=0.75)

                        # Pencerenin içeriğini temizle
                        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                        img = Image.fromarray(frame)
                        img = ImageTk.PhotoImage(image=img)
                        label.config(text=word)
                        panel.img = img
                        panel.config(image=img)
                        panel.update()

                        if cv2.waitKey(60) & 0xFF == ord('q'):
                            break
        else:
            letters = [letter for letter in word]
            for i, letter in enumerate(letters):
                if letter in letter_dict:
                    video_path = letter_dict[letter]
                    video = cv2.VideoCapture(video_path)
                    if not video.isOpened():
                        print(f"Hata: {letter} videosu açılamadı.")

                    while oynatma_devam:
                        ret, frame = video.read()
                        if not ret:
                            break

                        frame = cv2.resize(frame, None, fx=1.85, fy=1.85)

                        # Pencerenin içeriğini temizle
                        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                        img = Image.fromarray(frame)
                        img = ImageTk.PhotoImage(image=img)
                        label.config(text=word)
                        panel.img = img
                        panel.config(image=img)
                        panel.update()

                        if cv2.waitKey(8) & 0xFF == ord('q'):
                            break

    # Her kelime için video_dict içinde eşleşen key değerini ara
    """for kelime in kelimeler:
        #print("Kelime:", kelime)
        for key, value in word_dict.items():
            if kelime in key:
                #print("Eşleşti:", kelime)
                # Eşleşen key değerine karşılık gelen videoyu oynat
                cap = cv2.VideoCapture(value)
                if not cap.isOpened():
                    print(f"Hata: {key} videosu açılamadı.")
                    continue

                while oynatma_devam:
                    ret, frame = cap.read()
                    if not ret:
                        break

                    frame = cv2.resize(frame,None,fx=0.75, fy=0.75)

                    # Pencerenin içeriğini temizle
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    img = Image.fromarray(frame)
                    img = ImageTk.PhotoImage(image=img)
                    panel.img = img
                    panel.config(image=img)
                    panel.update()

                    if cv2.waitKey(15) & 0xFF == ord('q'):
                        break

                cap.release()
            if not oynatma_devam:
                break
    cv2.destroyAllWindows()"""


def App():
    global choose
    choose = ""
    while choose != 3:
        print("  Hoş Geldiniz.  ")
        print("-----------------")
        print("1. Yeni Kayıt Ekle")
        print("2. Var Olan Kaydı Kullan")
        print("3. Çıkış")
        choose = input("Seçiminiz: ")

        if choose == "1":
            print("Morphologic çalışacak")
            WordAnalysis()
            print("MORPHOLOGIC BİTTİ")
        elif choose == "2":
            WordAnalysis()
        elif choose == "3":
            break


def Quit():
    global oynatma_devam
    oynatma_devam = False
    root.destroy()


# Tkinter penceresini oluştur
root = tk.Tk()
root.title("Video Oynatıcı")
root.attributes('-fullscreen', True)

# Tek bir pencere oluştur
panel = tk.Label(root)
panel.place(relx=0.75, rely=0.5, anchor=tk.CENTER)

data_textbox = tk.Listbox(root, height=8, width=50, font=("Helvetica", 12))

image = Image.open("./Assets/image.png")
image = image.resize((20, 20))
quitButtonImage = ImageTk.PhotoImage(image)

button = tk.Button(root, image=quitButtonImage, command=Quit)
button.place(relx=0.99, rely=0.02, anchor=tk.CENTER)

label = tk.Label(root, font=("Helvetica", 25))
label.place(relx=0.75, rely=0.80, anchor=tk.CENTER)


def ShowTextbox():
    data_textbox.place(relx=0.15, rely=0.5, anchor=tk.CENTER)
    existFileSelectButton.place_forget()
    fileSelectButton.place_forget()
    backButton.place(rely=0.65, relx=0.1, anchor=tk.CENTER)
    welcomeLabel.place_forget()


def HideTextbox():
    data_textbox.place_forget()
    existFileSelectButton.place(rely=0.65, relx=0.1, anchor=tk.CENTER)
    fileSelectButton.place(rely=0.70, relx=0.1, anchor=tk.CENTER)
    backButton.place_forget()
    welcomeLabel.place(relx=0.10, rely=0.5, anchor=tk.CENTER)


def select_from_system():
    ShowTextbox()


fileSelectButton = tk.Button(root, text="Dosya Seç", command=SelectFile, width=20, foreground="white",
                             background="blue", font=("Helvetica", 12), padx=10, pady=5)
fileSelectButton.place(rely=0.70, relx=0.1, anchor=tk.CENTER)

existFileSelectButton = tk.Button(root, text="Sistemden Dosya Seç", command=select_from_system, width=20,
                                  foreground="white", background="blue", font=("Helvetica", 12), padx=10, pady=5)
existFileSelectButton.place(rely=0.65, relx=0.1, anchor=tk.CENTER)

backButton = tk.Button(root, text="Geri", command=HideTextbox, width=20, foreground="white", background="blue",
                       font=("Helvetica", 12), padx=10, pady=5)

welcomeLabel = tk.Label(root, text="Hoş Geldiniz", font=("Helvetica", 30))
welcomeLabel.place(relx=0.10, rely=0.5, anchor=tk.CENTER)

existRecordLabel = tk.Label(root, text="Hoş Geldiniz", font=("Helvetica", 30))

data_textbox.bind('<Double-1>', OnRecordNameClick)

# GetFirestoreData()

# Tkinter penceresini çalıştır
root.mainloop()
