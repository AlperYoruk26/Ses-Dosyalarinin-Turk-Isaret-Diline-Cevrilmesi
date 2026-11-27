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

# Video dosyalarını bir sözlük yapısında saklayalım
word_dict = {
    "aşk": "./IsaretDiliVideo/harfler/a/aşk.mp4",
    "abartmak": "./IsaretDiliVideo/harfler/a/abartmak.mp4",
    "abdest": "./IsaretDiliVideo/harfler/a/abdest.mp4",
    "abi": "./IsaretDiliVideo/harfler/a/abi.mp4",
    "abla": "./IsaretDiliVideo/harfler/a/abla.mp4",
    "acaba": "./IsaretDiliVideo/harfler/a/acaba.mp4",
    "acele": "./IsaretDiliVideo/harfler/a/acele.mp4",
    "acemi": "./IsaretDiliVideo/harfler/a/acemi.mp4",
    "acil": "./IsaretDiliVideo/harfler/a/acil.mp4",
    "acı çekmek": "./IsaretDiliVideo/harfler/a/acı çekmek.mp4",
    "acı": "./IsaretDiliVideo/harfler/a/acı.mp4",
    "acımak": "./IsaretDiliVideo/harfler/a/acımak.mp4",
    "ad": "./IsaretDiliVideo/harfler/a/ad.mp4",
    "ada": "./IsaretDiliVideo/harfler/a/ada.mp4",
    "adalet": "./IsaretDiliVideo/harfler/a/adalet.mp4",
    "adam": "./IsaretDiliVideo/harfler/a/adam.mp4",
    "aday": "./IsaretDiliVideo/harfler/a/aday.mp4",
    "adet": "./IsaretDiliVideo/harfler/a/adet.mp4",
    "adres": "./IsaretDiliVideo/harfler/a/adres.mp4",
    "aferin": "./IsaretDiliVideo/harfler/a/aferin.mp4",
    "affetmek": "./IsaretDiliVideo/harfler/a/affetmek.mp4",
    "afiş": "./IsaretDiliVideo/harfler/a/afiş.mp4",
    "aile": "./IsaretDiliVideo/harfler/a/aile.mp4",
    "ait": "./IsaretDiliVideo/harfler/a/ait.mp4",
    "akciğer": "./IsaretDiliVideo/harfler/a/akciğer.mp4",
    "akla gelmek": "./IsaretDiliVideo/harfler/a/akla gelmek.mp4",
    "akmak": "./IsaretDiliVideo/harfler/a/akmak.mp4",
    "akraba": "./IsaretDiliVideo/harfler/a/akraba.mp4",
    "aktarmak": "./IsaretDiliVideo/harfler/a/aktarmak.mp4",
    "akıcı": "./IsaretDiliVideo/harfler/a/akıcı.mp4",
    "akıl": "./IsaretDiliVideo/harfler/a/akıl.mp4",
    "akıllı": "./IsaretDiliVideo/harfler/a/akıllı.mp4",
    "akılsız": "./IsaretDiliVideo/harfler/a/akılsız.mp4",
    "akıtmak": "./IsaretDiliVideo/harfler/a/akıtmak.mp4",
    "akşam": "./IsaretDiliVideo/harfler/a/akşam.mp4",
    "alaka": "./IsaretDiliVideo/harfler/a/alaka.mp4",
    "alan": "./IsaretDiliVideo/harfler/a/alan.mp4",
    "alay": "./IsaretDiliVideo/harfler/a/alay.mp4",
    "aldatmak": "./IsaretDiliVideo/harfler/a/aldatmak.mp4",
    "alerji": "./IsaretDiliVideo/harfler/a/alerji.mp4",
    "alet": "./IsaretDiliVideo/harfler/a/alet.mp4",
    "alfabe": "./IsaretDiliVideo/harfler/a/alfabe.mp4",
    "alkol": "./IsaretDiliVideo/harfler/a/alkol.mp4",
    "alkış": "./IsaretDiliVideo/harfler/a/alkış.mp4",
    "allah": "./IsaretDiliVideo/harfler/a/allah.mp4",
    "almak": "./IsaretDiliVideo/harfler/a/almak.mp4",
    "alman": "./IsaretDiliVideo/harfler/a/alman.mp4",
    "alt": "./IsaretDiliVideo/harfler/a/alt.mp4",
    "altyazı": "./IsaretDiliVideo/harfler/a/altyazı.mp4",
    "altın": "./IsaretDiliVideo/harfler/a/altın.mp4",
    "alçalmak": "./IsaretDiliVideo/harfler/a/alçalmak.mp4",
    "alçı": "./IsaretDiliVideo/harfler/a/alçı.mp4",
    "alın": "./IsaretDiliVideo/harfler/a/alın.mp4",
    "alınmak": "./IsaretDiliVideo/harfler/a/alınmak.mp4",
    "alışmak": "./IsaretDiliVideo/harfler/a/alışmak.mp4",
    "alıştırmak": "./IsaretDiliVideo/harfler/a/alıştırmak.mp4",
    "alışveriş": "./IsaretDiliVideo/harfler/a/alışveriş.mp4",
    "ama": "./IsaretDiliVideo/harfler/a/ama.mp4",
    "aman": "./IsaretDiliVideo/harfler/a/aman.mp4",
    "ambulans": "./IsaretDiliVideo/harfler/a/ambulans.mp4",
    "amca": "./IsaretDiliVideo/harfler/a/amca.mp4",
    "ameliyat": "./IsaretDiliVideo/harfler/a/ameliyat.mp4",
    "amin": "./IsaretDiliVideo/harfler/a/amin.mp4",
    "amir": "./IsaretDiliVideo/harfler/a/amir.mp4",
    "an": "./IsaretDiliVideo/harfler/a/an.mp4",
    "ana": "./IsaretDiliVideo/harfler/a/ana.mp4",
    "anadolu": "./IsaretDiliVideo/harfler/a/anadolu.mp4",
    "anahtar": "./IsaretDiliVideo/harfler/a/anahtar.mp4",
    "anaokulu": "./IsaretDiliVideo/harfler/a/anaokulu.mp4",
    "anlam": "./IsaretDiliVideo/harfler/a/anlam.mp4",
    "anlamak": "./IsaretDiliVideo/harfler/a/anlamak.mp4",
    "anlatmak": "./IsaretDiliVideo/harfler/a/anlatmak.mp4",
    "anlaşma": "./IsaretDiliVideo/harfler/a/anlaşma.mp4",
    "anlaşmak": "./IsaretDiliVideo/harfler/a/anlaşmak.mp4",
    "anne": "./IsaretDiliVideo/harfler/a/anne.mp4",
    "anneanne": "./IsaretDiliVideo/harfler/a/anneanne.mp4",
    "ansızın": "./IsaretDiliVideo/harfler/a/ansızın.mp4",
    "anten": "./IsaretDiliVideo/harfler/a/anten.mp4",
    "antlaşma": "./IsaretDiliVideo/harfler/a/antlaşma.mp4",
    "antrenman": "./IsaretDiliVideo/harfler/a/antrenman.mp4",
    "antrenör": "./IsaretDiliVideo/harfler/a/antrenör.mp4",
    "apartman": "./IsaretDiliVideo/harfler/a/apartman.mp4",
    "aptal": "./IsaretDiliVideo/harfler/a/aptal.mp4",
    "ara": "./IsaretDiliVideo/harfler/a/ara.mp4",
    "araba kullanmak": "./IsaretDiliVideo/harfler/a/araba kullanmak.mp4",
    "araba": "./IsaretDiliVideo/harfler/a/araba.mp4",
    "aralık": "./IsaretDiliVideo/harfler/a/aralık.mp4",
    "aramak": "./IsaretDiliVideo/harfler/a/aramak.mp4",
    "arap": "./IsaretDiliVideo/harfler/a/arap.mp4",
    "araştırma": "./IsaretDiliVideo/harfler/a/araştırma.mp4",
    "araştırmak": "./IsaretDiliVideo/harfler/a/araştırmak.mp4",
    "arka": "./IsaretDiliVideo/harfler/a/arka.mp4",
    "arkadaş": "./IsaretDiliVideo/harfler/a/arkadaş.mp4",
    "artmak": "./IsaretDiliVideo/harfler/a/artmak.mp4",
    "artı": "./IsaretDiliVideo/harfler/a/artı.mp4",
    "artırmak": "./IsaretDiliVideo/harfler/a/artırmak.mp4",
    "arzu": "./IsaretDiliVideo/harfler/a/arzu.mp4",
    "asgari": "./IsaretDiliVideo/harfler/a/asgari.mp4",
    "asker": "./IsaretDiliVideo/harfler/a/asker.mp4",
    "asla": "./IsaretDiliVideo/harfler/a/asla.mp4",
    "aslan": "./IsaretDiliVideo/harfler/a/aslan.mp4",
    "asmak": "./IsaretDiliVideo/harfler/a/asmak.mp4",
    "at": "./IsaretDiliVideo/harfler/a/at.mp4",
    "ateş": "./IsaretDiliVideo/harfler/a/ateş.mp4",
    "atkı": "./IsaretDiliVideo/harfler/a/atkı.mp4",
    "atlamak": "./IsaretDiliVideo/harfler/a/atlamak.mp4",
    "atmak": "./IsaretDiliVideo/harfler/a/atmak.mp4",
    "atılmak": "./IsaretDiliVideo/harfler/a/atılmak.mp4",
    "atıştırmak": "./IsaretDiliVideo/harfler/a/atıştırmak.mp4",
    "avans": "./IsaretDiliVideo/harfler/a/avans.mp4",
    "avantaj": "./IsaretDiliVideo/harfler/a/avantaj.mp4",
    "avukat": "./IsaretDiliVideo/harfler/a/avukat.mp4",
    "ay": "./IsaretDiliVideo/harfler/a/ay.mp4",
    "ayak": "./IsaretDiliVideo/harfler/a/ayak.mp4",
    "ayakkabı": "./IsaretDiliVideo/harfler/a/ayakkabı.mp4",
    "ayarlamak": "./IsaretDiliVideo/harfler/a/ayarlamak.mp4",
    "aylık": "./IsaretDiliVideo/harfler/a/aylık.mp4",
    "ayna": "./IsaretDiliVideo/harfler/a/ayna.mp4",
    "aynen": "./IsaretDiliVideo/harfler/a/aynen.mp4",
    "aynı": "./IsaretDiliVideo/harfler/a/aynı.mp4",
    "ayran": "./IsaretDiliVideo/harfler/a/ayran.mp4",
    "ayrı": "./IsaretDiliVideo/harfler/a/ayrı.mp4",
    "ayrılmak": "./IsaretDiliVideo/harfler/a/ayrılmak.mp4",
    "ayrımcı": "./IsaretDiliVideo/harfler/a/ayrımcı.mp4",
    "ayrımcılık": "./IsaretDiliVideo/harfler/a/ayrımcılık.mp4",
    "ayıp": "./IsaretDiliVideo/harfler/a/ayıp.mp4",
    "ayırmak": "./IsaretDiliVideo/harfler/a/ayırmak.mp4",
    "az": "./IsaretDiliVideo/harfler/a/az.mp4",
    "azalmak": "./IsaretDiliVideo/harfler/a/azalmak.mp4",
    "azaltmak": "./IsaretDiliVideo/harfler/a/azaltmak.mp4",
    "azim": "./IsaretDiliVideo/harfler/a/azim.mp4",
    "aç": "./IsaretDiliVideo/harfler/a/aç.mp4",
    "açgözlü": "./IsaretDiliVideo/harfler/a/açgözlü.mp4",
    "açlık": "./IsaretDiliVideo/harfler/a/açlık.mp4",
    "açmak": "./IsaretDiliVideo/harfler/a/açmak.mp4",
    "açık": "./IsaretDiliVideo/harfler/a/açık.mp4",
    "açıklamak": "./IsaretDiliVideo/harfler/a/açıklamak.mp4",
    "açılmak": "./IsaretDiliVideo/harfler/a/açılmak.mp4",
    "ağaç": "./IsaretDiliVideo/harfler/a/ağaç.mp4",
    "ağlamak": "./IsaretDiliVideo/harfler/a/ağlamak.mp4",
    "ağrı": "./IsaretDiliVideo/harfler/a/ağrı.mp4",
    "ağrımak": "./IsaretDiliVideo/harfler/a/ağrımak.mp4",
    "ağrıtmak": "./IsaretDiliVideo/harfler/a/ağrıtmak.mp4",
    "ağustos": "./IsaretDiliVideo/harfler/a/ağustos.mp4",
    "ağır": "./IsaretDiliVideo/harfler/a/ağır.mp4",
    "ağız": "./IsaretDiliVideo/harfler/a/ağız.mp4",
    "aşağı": "./IsaretDiliVideo/harfler/a/aşağı.mp4",
    "aşağılamak": "./IsaretDiliVideo/harfler/a/aşağılamak.mp4",
    "aşçı": "./IsaretDiliVideo/harfler/a/aşçı.mp4",
    "aşı": "./IsaretDiliVideo/harfler/a/aşı.mp4",
    "aşık olmak": "./IsaretDiliVideo/harfler/a/aşık olmak.mp4",
    "at": "./IsaretDiliVideo/harfler/a/at",
    "ateş": "./IsaretDiliVideo/harfler/a/ateş.mp4",
    "atkı": "./IsaretDiliVideo/harfler/a/atkı.mp4",
    "atlamak": "./IsaretDiliVideo/harfler/a/atlamak.mp4",
    "atmak": "./IsaretDiliVideo/harfler/a/atmak.mp4",
    "atılmak": "./IsaretDiliVideo/harfler/a/atılmak.mp4",
    "atıştırmak": "./IsaretDiliVideo/harfler/a/atıştırmak.mp4",
    "avans": "./IsaretDiliVideo/harfler/a/avans.mp4",
    "avantaj": "./IsaretDiliVideo/harfler/a/avantaj.mp4",
    "avukat": "./IsaretDiliVideo/harfler/a/avukat.mp4",
    "ay": "./IsaretDiliVideo/harfler/a/ay.mp4",
    "ayak": "./IsaretDiliVideo/harfler/a/ayak.mp4",
    "ayakkabı": "./IsaretDiliVideo/harfler/a/ayakkabı.mp4",
    "ayarlamak": "./IsaretDiliVideo/harfler/a/ayarlamak.mp4",
    "aylık": "./IsaretDiliVideo/harfler/a/aylık.mp4",
    "ayna": "./IsaretDiliVideo/harfler/a/ayna.mp4",
    "aynen": "./IsaretDiliVideo/harfler/a/aynen.mp4",
    "aynı": "./IsaretDiliVideo/harfler/a/aynı.mp4",
    "ayran": "./IsaretDiliVideo/harfler/a/ayran.mp4",
    "ayrı": "./IsaretDiliVideo/harfler/a/ayrı.mp4",
    "ayrılmak": "./IsaretDiliVideo/harfler/a/ayrılmak.mp4",
    "ayrımcı": "./IsaretDiliVideo/harfler/a/ayrımcı.mp4",
    "ayrımcılık": "./IsaretDiliVideo/harfler/a/ayrımcılık.mp4",
    "ayıp": "./IsaretDiliVideo/harfler/a/ayıp.mp4",
    "ayırmak": "./IsaretDiliVideo/harfler/a/ayırmak.mp4",
    "az": "./IsaretDiliVideo/harfler/a/az.mp4",
    "azalmak": "./IsaretDiliVideo/harfler/a/azalmak.mp4",
    "azaltmak": "./IsaretDiliVideo/harfler/a/azaltmak.mp4",
    "azim": "./IsaretDiliVideo/harfler/a/azim.mp4",

    "baba": "./IsaretDiliVideo/harfler/b/baba.mp4",
    "babaanne": "./IsaretDiliVideo/harfler/b/babaanne.mp4",
    "bacak": "./IsaretDiliVideo/harfler/b/bacak.mp4",
    "badana": "./IsaretDiliVideo/harfler/b/badana.mp4",
    "bahçe": "./IsaretDiliVideo/harfler/b/bahçe.mp4",
    "bahşiş": "./IsaretDiliVideo/harfler/b/bahşiş.mp4",
    "bakkal": "./IsaretDiliVideo/harfler/b/bakkal.mp4",
    "baklava": "./IsaretDiliVideo/harfler/b/baklava.mp4",
    "bakmak": "./IsaretDiliVideo/harfler/b/bakmak.mp4",
    "bakım": "./IsaretDiliVideo/harfler/b/bakım.mp4",
    "bakış": "./IsaretDiliVideo/harfler/b/bakış.mp4",
    "bakışma": "./IsaretDiliVideo/harfler/b/bakışma.mp4",
    "bakışmak": "./IsaretDiliVideo/harfler/b/bakışmak.mp4",
    "bal": "./IsaretDiliVideo/harfler/b/bal.mp4",
    "balkon": "./IsaretDiliVideo/harfler/b/balkon.mp4",
    "balon": "./IsaretDiliVideo/harfler/b/balon.mp4",
    "balta": "./IsaretDiliVideo/harfler/b/balta.mp4",
    "baltalamak": "./IsaretDiliVideo/harfler/b/baltalamak.mp4",
    "balık": "./IsaretDiliVideo/harfler/b/balık.mp4",
    "bank": "./IsaretDiliVideo/harfler/b/bank.mp4",
    "banka": "./IsaretDiliVideo/harfler/b/banka.mp4",
    "bantlamak": "./IsaretDiliVideo/harfler/b/bantlamak.mp4",
    "banyo": "./IsaretDiliVideo/harfler/b/banyo.mp4",
    "bar": "./IsaretDiliVideo/harfler/b/bar.mp4",
    "bardak": "./IsaretDiliVideo/harfler/b/bardak.mp4",
    "barış": "./IsaretDiliVideo/harfler/b/barış.mp4",
    "barışmak": "./IsaretDiliVideo/harfler/b/barışmak.mp4",
    "basit": "./IsaretDiliVideo/harfler/b/basit.mp4",
    "basketbol": "./IsaretDiliVideo/harfler/b/basketbol.mp4",
    "basmak": "./IsaretDiliVideo/harfler/b/basmak.mp4",
    "batmak": "./IsaretDiliVideo/harfler/b/batmak.mp4",
    "batı": "./IsaretDiliVideo/harfler/b/batı.mp4",
    "bavul": "./IsaretDiliVideo/harfler/b/bavul.mp4",
    "bay": "./IsaretDiliVideo/harfler/b/bay.mp4",
    "bayat": "./IsaretDiliVideo/harfler/b/bayat.mp4",
    "bayrak": "./IsaretDiliVideo/harfler/b/bayrak.mp4",
    "bayram": "./IsaretDiliVideo/harfler/b/bayram.mp4",
    "bayılmak": "./IsaretDiliVideo/harfler/b/bayılmak.mp4",
    "bağlamak": "./IsaretDiliVideo/harfler/b/bağlamak.mp4",
    "bağlanmak": "./IsaretDiliVideo/harfler/b/bağlanmak.mp4",
    "bağlı": "./IsaretDiliVideo/harfler/b/bağlı.mp4",
    "bağımsız": "./IsaretDiliVideo/harfler/b/bağımsız.mp4",
    "bağırmak": "./IsaretDiliVideo/harfler/b/bağırmak.mp4",
    "baş": "./IsaretDiliVideo/harfler/b/baş.mp4",
    "başarmak": "./IsaretDiliVideo/harfler/b/başarmak.mp4",
    "başarı": "./IsaretDiliVideo/harfler/b/başarı.mp4",
    "başarılı": "./IsaretDiliVideo/harfler/b/başarılı.mp4",
    "başarısızlık": "./IsaretDiliVideo/harfler/b/başarısızlık.mp4",
    "başbakan": "./IsaretDiliVideo/harfler/b/başbakan.mp4",
    "başka": "./IsaretDiliVideo/harfler/b/başka.mp4",
    "başkan": "./IsaretDiliVideo/harfler/b/başkan.mp4",
    "başlamak": "./IsaretDiliVideo/harfler/b/başlamak.mp4",
    "başparmak": "./IsaretDiliVideo/harfler/b/başparmak.mp4",
    "başvurmak": "./IsaretDiliVideo/harfler/b/başvurmak.mp4",
    "başvuru": "./IsaretDiliVideo/harfler/b/başvuru.mp4",
    "başörtüsü": "./IsaretDiliVideo/harfler/b/başörtüsü.mp4",
    "bebek": "./IsaretDiliVideo/harfler/b/bebek.mp4",
    "bedava": "./IsaretDiliVideo/harfler/b/bedava.mp4",
    "beden": "./IsaretDiliVideo/harfler/b/beden.mp4",
    "bekar": "./IsaretDiliVideo/harfler/b/bekar.mp4",
    "beklemek": "./IsaretDiliVideo/harfler/b/beklemek.mp4",
    "bel": "./IsaretDiliVideo/harfler/b/bel.mp4",
    "belediye": "./IsaretDiliVideo/harfler/b/belediye.mp4",
    "belgesel": "./IsaretDiliVideo/harfler/b/belgesel.mp4",
    "belki": "./IsaretDiliVideo/harfler/b/belki.mp4",
    "belli": "./IsaretDiliVideo/harfler/b/belli.mp4",
    "bembeyaz": "./IsaretDiliVideo/harfler/b/bembeyaz.mp4",
    "ben": "./IsaretDiliVideo/harfler/b/ben.mp4",
    "bence": "./IsaretDiliVideo/harfler/b/bence.mp4",
    "bencil": "./IsaretDiliVideo/harfler/b/bencil.mp4",
    "benim": "./IsaretDiliVideo/harfler/b/benim.mp4",
    "benzemek": "./IsaretDiliVideo/harfler/b/benzemek.mp4",
    "benzetmek": "./IsaretDiliVideo/harfler/b/benzetmek.mp4",
    "benzin": "./IsaretDiliVideo/harfler/b/benzin.mp4",
    "beraber": "./IsaretDiliVideo/harfler/b/beraber.mp4",
    "berbat": "./IsaretDiliVideo/harfler/b/berbat.mp4",
    "beri": "./IsaretDiliVideo/harfler/b/beri.mp4",
    "besbelli": "./IsaretDiliVideo/harfler/b/besbelli.mp4",
    "besmele": "./IsaretDiliVideo/harfler/b/besmele.mp4",
    "beyaz": "./IsaretDiliVideo/harfler/b/beyaz.mp4",
    "beyin": "./IsaretDiliVideo/harfler/b/beyin.mp4",
    "bezen": "./IsaretDiliVideo/harfler/b/bezen.mp4",
    "beğenmek": "./IsaretDiliVideo/harfler/b/beğenmek.mp4",
    "biber": "./IsaretDiliVideo/harfler/b/biber.mp4",
    "bilardo": "./IsaretDiliVideo/harfler/b/bilardo.mp4",
    "bileme": "./IsaretDiliVideo/harfler/b/bileme.mp4",
    "bilet": "./IsaretDiliVideo/harfler/b/bilet.mp4",
    "bilezik": "./IsaretDiliVideo/harfler/b/bilezik.mp4",
    "bilgi verme": "./IsaretDiliVideo/harfler/b/bilgi verme.mp4",
    "bilgi": "./IsaretDiliVideo/harfler/b/bilgi.mp4",
    "bilgisayar": "./IsaretDiliVideo/harfler/b/bilgisayar.mp4",
    "bilmek": "./IsaretDiliVideo/harfler/b/bilmek.mp4",
    "bina": "./IsaretDiliVideo/harfler/b/bina.mp4",
    "binmek": "./IsaretDiliVideo/harfler/b/binmek.mp4",
    "bir şey": "./IsaretDiliVideo/harfler/b/bir şey.mp4",
    "bir": "./IsaretDiliVideo/harfler/b/bir.mp4",
    "bira": "./IsaretDiliVideo/harfler/b/bira.mp4",
    "biraz": "./IsaretDiliVideo/harfler/b/biraz.mp4",
    "birbiri": "./IsaretDiliVideo/harfler/b/birbiri.mp4",
    "biri": "./IsaretDiliVideo/harfler/b/biri.mp4",
    "biriktirmek": "./IsaretDiliVideo/harfler/b/biriktirmek.mp4",
    "birinci": "./IsaretDiliVideo/harfler/b/birinci.mp4",
    "birkaç": "./IsaretDiliVideo/harfler/b/birkaç.mp4",
    "birleşmek": "./IsaretDiliVideo/harfler/b/birleşmek.mp4",
    "birlik": "./IsaretDiliVideo/harfler/b/birlik.mp4",
    "birlikte": "./IsaretDiliVideo/harfler/b/birlikte.mp4",
    "bisiklet": "./IsaretDiliVideo/harfler/b/bisiklet.mp4",
    "bitirmek": "./IsaretDiliVideo/harfler/b/bitirmek.mp4",
    "bitmek": "./IsaretDiliVideo/harfler/b/bitmek.mp4",
    "biz": "./IsaretDiliVideo/harfler/b/biz.mp4",
    "bluz": "./IsaretDiliVideo/harfler/b/bluz.mp4",
    "bok": "./IsaretDiliVideo/harfler/b/bok.mp4",
    "bol": "./IsaretDiliVideo/harfler/b/bol.mp4",
    "bomba": "./IsaretDiliVideo/harfler/b/bomba.mp4",
    "bombalamak": "./IsaretDiliVideo/harfler/b/bombalamak.mp4",
    "boru": "./IsaretDiliVideo/harfler/b/boru.mp4",
    "borç": "./IsaretDiliVideo/harfler/b/borç.mp4",
    "borçlanmak": "./IsaretDiliVideo/harfler/b/borçlanmak.mp4",
    "bot": "./IsaretDiliVideo/harfler/b/bot.mp4",
    "bowling": "./IsaretDiliVideo/harfler/b/bowling.mp4",
    "boy": "./IsaretDiliVideo/harfler/b/boy.mp4",
    "boya": "./IsaretDiliVideo/harfler/b/boya.mp4",
    "boyamak": "./IsaretDiliVideo/harfler/b/boyamak.mp4",
    "boynuz": "./IsaretDiliVideo/harfler/b/boynuz.mp4",
    "boyun": "./IsaretDiliVideo/harfler/b/boyun.mp4",
    "bozuk": "./IsaretDiliVideo/harfler/b/bozuk.mp4",
    "bozulmak": "./IsaretDiliVideo/harfler/b/bozulmak.mp4",
    "boğa": "./IsaretDiliVideo/harfler/b/boğa.mp4",
    "boğaz": "./IsaretDiliVideo/harfler/b/boğaz.mp4",
    "boğulmak": "./IsaretDiliVideo/harfler/b/boğulmak.mp4",
    "boş vermek": "./IsaretDiliVideo/harfler/b/boş vermek.mp4",
    "boş": "./IsaretDiliVideo/harfler/b/boş.mp4",
    "boşanmak": "./IsaretDiliVideo/harfler/b/boşanmak.mp4",
    "bravo": "./IsaretDiliVideo/harfler/b/bravo.mp4",
    "bu": "./IsaretDiliVideo/harfler/b/bu.mp4",
    "bugün": "./IsaretDiliVideo/harfler/b/bugün.mp4",
    "buhar": "./IsaretDiliVideo/harfler/b/buhar.mp4",
    "bulanmak": "./IsaretDiliVideo/harfler/b/bulanmak.mp4",
    "bulantı": "./IsaretDiliVideo/harfler/b/bulantı.mp4",
    "bulanık": "./IsaretDiliVideo/harfler/b/bulanık.mp4",
    "bulaşmak": "./IsaretDiliVideo/harfler/b/bulaşmak.mp4",
    "bulaşık": "./IsaretDiliVideo/harfler/b/bulaşık.mp4",
    "bulgur": "./IsaretDiliVideo/harfler/b/bulgur.mp4",
    "bulmak": "./IsaretDiliVideo/harfler/b/bulmak.mp4",
    "bulut": "./IsaretDiliVideo/harfler/b/bulut.mp4",
    "buluşmak": "./IsaretDiliVideo/harfler/b/buluşmak.mp4",
    "bunalmak": "./IsaretDiliVideo/harfler/b/bunalmak.mp4",
    "bura": "./IsaretDiliVideo/harfler/b/bura.mp4",
    "burada": "./IsaretDiliVideo/harfler/b/burada.mp4",
    "burun": "./IsaretDiliVideo/harfler/b/burun.mp4",
    "buruşuk": "./IsaretDiliVideo/harfler/b/buruşuk.mp4",
    "buyurmak": "./IsaretDiliVideo/harfler/b/buyurmak.mp4",
    "buz": "./IsaretDiliVideo/harfler/b/buz.mp4",
    "buzdolabı": "./IsaretDiliVideo/harfler/b/buzdolabı.mp4",
    "buçuk": "./IsaretDiliVideo/harfler/b/buçuk.mp4",
    "böbrek": "./IsaretDiliVideo/harfler/b/böbrek.mp4",
    "bölge": "./IsaretDiliVideo/harfler/b/bölge.mp4",
    "bölme": "./IsaretDiliVideo/harfler/b/bölme.mp4",
    "bölmek": "./IsaretDiliVideo/harfler/b/bölmek.mp4",
    "bölüm": "./IsaretDiliVideo/harfler/b/bölüm.mp4",
    "börek": "./IsaretDiliVideo/harfler/b/börek.mp4",
    "böyle": "./IsaretDiliVideo/harfler/b/böyle.mp4",
    "bütün": "./IsaretDiliVideo/harfler/b/bütün.mp4",
    "büyük": "./IsaretDiliVideo/harfler/b/büyük.mp4",
    "büyükşehir": "./IsaretDiliVideo/harfler/b/büyükşehir.mp4",
    "büyüme": "./IsaretDiliVideo/harfler/b/büyüme.mp4",
    "büyümek": "./IsaretDiliVideo/harfler/b/büyümek.mp4",
    "büyütmek": "./IsaretDiliVideo/harfler/b/büyütmek.mp4",
    "bıkmak": "./IsaretDiliVideo/harfler/b/bıkmak.mp4",
    "bırakmak": "./IsaretDiliVideo/harfler/b/bırakmak.mp4",
    "bıyık": "./IsaretDiliVideo/harfler/b/bıyık.mp4",
    "bıçak": "./IsaretDiliVideo/harfler/b/bıçak.mp4",
    "bıçaklamak": "./IsaretDiliVideo/harfler/b/bıçaklamak.mp4",

    "cadde": "./IsaretDiliVideo/harfler/c/cadde.mp4",
    "cahil": "./IsaretDiliVideo/harfler/c/cahil.mp4",
    "cam": "./IsaretDiliVideo/harfler/c/cam.mp4",
    "cami": "./IsaretDiliVideo/harfler/c/cami.mp4",
    "can": "./IsaretDiliVideo/harfler/c/can.mp4",
    "canavar": "./IsaretDiliVideo/harfler/c/canavar.mp4",
    "canlı": "./IsaretDiliVideo/harfler/c/canlı.mp4",
    "canı sıkılmak": "./IsaretDiliVideo/harfler/c/canı sıkılmak.mp4",
    "canı çekmek": "./IsaretDiliVideo/harfler/c/canı çekmek.mp4",
    "cd": "./IsaretDiliVideo/harfler/c/cd.mp4",
    "cennet": "./IsaretDiliVideo/harfler/c/cennet.mp4",
    "cep telefonu": "./IsaretDiliVideo/harfler/c/cep telefonu.mp4",
    "cep": "./IsaretDiliVideo/harfler/c/cep.mp4",
    "cesaret": "./IsaretDiliVideo/harfler/c/cesaret.mp4",
    "cesur": "./IsaretDiliVideo/harfler/c/cesur.mp4",
    "cevaplamak": "./IsaretDiliVideo/harfler/c/cevaplamak.mp4",
    "ceza vermek": "./IsaretDiliVideo/harfler/c/ceza vermek.mp4",
    "ceza": "./IsaretDiliVideo/harfler/c/ceza.mp4",
    "ciddi": "./IsaretDiliVideo/harfler/c/ciddi.mp4",
    "cild": "./IsaretDiliVideo/harfler/c/cild.mp4",
    "cimri": "./IsaretDiliVideo/harfler/c/cimri.mp4",
    "ciğer": "./IsaretDiliVideo/harfler/c/ciğer.mp4",
    "coğrafya": "./IsaretDiliVideo/harfler/c/coğrafya.mp4",
    "cuma": "./IsaretDiliVideo/harfler/c/cuma.mp4",
    "cumartesi": "./IsaretDiliVideo/harfler/c/cumartesi.mp4",
    "cumhurbaşkanı": "./IsaretDiliVideo/harfler/c/cumhurbaşkanı.mp4",
    "cumhuriyet": "./IsaretDiliVideo/harfler/c/cumhuriyet.mp4",
    "cümle": "./IsaretDiliVideo/harfler/c/cümle.mp4",
    "cımbız": "./IsaretDiliVideo/harfler/c/cımbız.mp4",

    "çabuk": "./IsaretDiliVideo/harfler/ç/çabuk.mp4",
    "çadır": "./IsaretDiliVideo/harfler/ç/çadır.mp4",
    "çalmak": "./IsaretDiliVideo/harfler/ç/çalmak.mp4",
    "çalışmak": "./IsaretDiliVideo/harfler/ç/çalışmak.mp4",
    "çamaşır": "./IsaretDiliVideo/harfler/ç/çamaşır.mp4",
    "çamur": "./IsaretDiliVideo/harfler/ç/çamur.mp4",
    "çanta": "./IsaretDiliVideo/harfler/ç/çanta.mp4",
    "çare": "./IsaretDiliVideo/harfler/ç/çare.mp4",
    "çarpmak": "./IsaretDiliVideo/harfler/ç/çarpmak.mp4",
    "çarpı": "./IsaretDiliVideo/harfler/ç/çarpı.mp4",
    "çarpık": "./IsaretDiliVideo/harfler/ç/çarpık.mp4",
    "çarpım": "./IsaretDiliVideo/harfler/ç/çarpım.mp4",
    "çarşaf": "./IsaretDiliVideo/harfler/ç/çarşaf.mp4",
    "çarşamba": "./IsaretDiliVideo/harfler/ç/çarşamba.mp4",
    "çarşı": "./IsaretDiliVideo/harfler/ç/çarşı.mp4",
    "çatal": "./IsaretDiliVideo/harfler/ç/çatal.mp4",
    "çatlamak": "./IsaretDiliVideo/harfler/ç/çatlamak.mp4",
    "çatı": "./IsaretDiliVideo/harfler/ç/çatı.mp4",
    "çay": "./IsaretDiliVideo/harfler/ç/çay.mp4",
    "çağrı": "./IsaretDiliVideo/harfler/ç/çağrı.mp4",
    "çağırmak": "./IsaretDiliVideo/harfler/ç/çağırmak.mp4",
    "çekilmek": "./IsaretDiliVideo/harfler/ç/çekilmek.mp4",
    "çekim": "./IsaretDiliVideo/harfler/ç/çekim.mp4",
    "çekinmek": "./IsaretDiliVideo/harfler/ç/çekinmek.mp4",
    "çekiç": "./IsaretDiliVideo/harfler/ç/çekiç.mp4",
    "çekmek": "./IsaretDiliVideo/harfler/ç/çekmek.mp4",
    "çerçeve": "./IsaretDiliVideo/harfler/ç/çerçeve.mp4",
    "çevirmek": "./IsaretDiliVideo/harfler/ç/çevirmek.mp4",
    "çevre": "./IsaretDiliVideo/harfler/ç/çevre.mp4",
    "çeşit": "./IsaretDiliVideo/harfler/ç/çeşit.mp4",
    "çift": "./IsaretDiliVideo/harfler/ç/çift.mp4",
    "çiftlik": "./IsaretDiliVideo/harfler/ç/çiftlik.mp4",
    "çikolata": "./IsaretDiliVideo/harfler/ç/çikolata.mp4",
    "çile": "./IsaretDiliVideo/harfler/ç/çile.mp4",
    "çilek": "./IsaretDiliVideo/harfler/ç/çilek.mp4",
    "çingene": "./IsaretDiliVideo/harfler/ç/çingene.mp4",
    "çirkin": "./IsaretDiliVideo/harfler/ç/çirkin.mp4",
    "çivi": "./IsaretDiliVideo/harfler/ç/çivi.mp4",
    "çizgili": "./IsaretDiliVideo/harfler/ç/çizgili.mp4",
    "çizim": "./IsaretDiliVideo/harfler/ç/çizim.mp4",
    "çizmek": "./IsaretDiliVideo/harfler/ç/çizmek.mp4",
    "çiçek": "./IsaretDiliVideo/harfler/ç/çiçek.mp4",
    "çiğnemek": "./IsaretDiliVideo/harfler/ç/çiğnemek.mp4",
    "çiş": "./IsaretDiliVideo/harfler/ç/çiş.mp4",
    "çoban": "./IsaretDiliVideo/harfler/ç/çoban.mp4",
    "çocuk": "./IsaretDiliVideo/harfler/ç/çocuk.mp4",
    "çok": "./IsaretDiliVideo/harfler/ç/çok.mp4",
    "çorap": "./IsaretDiliVideo/harfler/ç/çorap.mp4",
    "çorba": "./IsaretDiliVideo/harfler/ç/çorba.mp4",
    "çoğalmak": "./IsaretDiliVideo/harfler/ç/çoğalmak.mp4",
    "çoğaltmak": "./IsaretDiliVideo/harfler/ç/çoğaltmak.mp4",
    "çubuk": "./IsaretDiliVideo/harfler/ç/çubuk.mp4",
    "çukur": "./IsaretDiliVideo/harfler/ç/çukur.mp4",
    "çöp": "./IsaretDiliVideo/harfler/ç/çöp.mp4",
    "çözüm": "./IsaretDiliVideo/harfler/ç/çözüm.mp4",
    "çünkü": "./IsaretDiliVideo/harfler/ç/çünkü.mp4",
    "çürük": "./IsaretDiliVideo/harfler/ç/çürük.mp4",
    "çürümek": "./IsaretDiliVideo/harfler/ç/çürümek.mp4",
    "çıkarmak": "./IsaretDiliVideo/harfler/ç/çıkarmak.mp4",
    "çıkartmak": "./IsaretDiliVideo/harfler/ç/çıkartmak.mp4",
    "çıkmak": "./IsaretDiliVideo/harfler/ç/çıkmak.mp4",
    "çıktı": "./IsaretDiliVideo/harfler/ç/çıktı.mp4",
    "çıplak": "./IsaretDiliVideo/harfler/ç/çıplak.mp4",

    "daha": "./IsaretDiliVideo/harfler/d/daha.mp4",
    "dahil": "./IsaretDiliVideo/harfler/d/dahil.mp4",
    "daire": "./IsaretDiliVideo/harfler/d/daire.mp4",
    "dakika": "./IsaretDiliVideo/harfler/d/dakika.mp4",
    "daktilo": "./IsaretDiliVideo/harfler/d/daktilo.mp4",
    "dalga": "./IsaretDiliVideo/harfler/d/dalga.mp4",
    "dalış": "./IsaretDiliVideo/harfler/d/dalış.mp4",
    "damar": "./IsaretDiliVideo/harfler/d/damar.mp4",
    "damla": "./IsaretDiliVideo/harfler/d/damla.mp4",
    "dans": "./IsaretDiliVideo/harfler/d/dans.mp4",
    "danışman": "./IsaretDiliVideo/harfler/d/danışman.mp4",
    "dar": "./IsaretDiliVideo/harfler/d/dar.mp4",
    "dava": "./IsaretDiliVideo/harfler/d/dava.mp4",
    "davet etmek": "./IsaretDiliVideo/harfler/d/davet etmek.mp4",
    "davet": "./IsaretDiliVideo/harfler/d/davet.mp4",
    "davul": "./IsaretDiliVideo/harfler/d/davul.mp4",
    "dayanmak": "./IsaretDiliVideo/harfler/d/dayanmak.mp4",
    "dayı": "./IsaretDiliVideo/harfler/d/dayı.mp4",
    "dağ": "./IsaretDiliVideo/harfler/d/dağ.mp4",
    "dağıtmak": "./IsaretDiliVideo/harfler/d/dağıtmak.mp4",
    "dede": "./IsaretDiliVideo/harfler/d/dede.mp4",
    "defa": "./IsaretDiliVideo/harfler/d/defa.mp4",
    "defter": "./IsaretDiliVideo/harfler/d/defter.mp4",
    "delege": "./IsaretDiliVideo/harfler/d/delege.mp4",
    "deli": "./IsaretDiliVideo/harfler/d/deli.mp4",
    "delil": "./IsaretDiliVideo/harfler/d/delil.mp4",
    "demir": "./IsaretDiliVideo/harfler/d/demir.mp4",
    "demokrasi": "./IsaretDiliVideo/harfler/d/demokrasi.mp4",
    "deneme": "./IsaretDiliVideo/harfler/d/deneme.mp4",
    "denemek": "./IsaretDiliVideo/harfler/d/denemek.mp4",
    "deniz": "./IsaretDiliVideo/harfler/d/deniz.mp4",
    "dere": "./IsaretDiliVideo/harfler/d/dere.mp4",
    "derece": "./IsaretDiliVideo/harfler/d/derece.mp4",
    "dergi": "./IsaretDiliVideo/harfler/d/dergi.mp4",
    "deri": "./IsaretDiliVideo/harfler/d/deri.mp4",
    "derin": "./IsaretDiliVideo/harfler/d/derin.mp4",
    "dernek": "./IsaretDiliVideo/harfler/d/dernek.mp4",
    "ders": "./IsaretDiliVideo/harfler/d/ders.mp4",
    "destek": "./IsaretDiliVideo/harfler/d/destek.mp4",
    "desteklemek": "./IsaretDiliVideo/harfler/d/desteklemek.mp4",
    "dev": "./IsaretDiliVideo/harfler/d/dev.mp4",
    "devam etmek": "./IsaretDiliVideo/harfler/d/devam etmek.mp4",
    "devamlı": "./IsaretDiliVideo/harfler/d/devamlı.mp4",
    "devamsız": "./IsaretDiliVideo/harfler/d/devamsız.mp4",
    "devlet": "./IsaretDiliVideo/harfler/d/devlet.mp4",
    "devralmak": "./IsaretDiliVideo/harfler/d/devralmak.mp4",
    "devretmek": "./IsaretDiliVideo/harfler/d/devretmek.mp4",
    "devrilmek": "./IsaretDiliVideo/harfler/d/devrilmek.mp4",
    "değer": "./IsaretDiliVideo/harfler/d/değer.mp4",
    "değerlendirmek": "./IsaretDiliVideo/harfler/d/değerlendirmek.mp4",
    "değerli": "./IsaretDiliVideo/harfler/d/değerli.mp4",
    "değil": "./IsaretDiliVideo/harfler/d/değil.mp4",
    "değirmen": "./IsaretDiliVideo/harfler/d/değirmen.mp4",
    "değişik": "./IsaretDiliVideo/harfler/d/değişik.mp4",
    "değişmek": "./IsaretDiliVideo/harfler/d/değişmek.mp4",
    "değiştirmek": "./IsaretDiliVideo/harfler/d/değiştirmek.mp4",
    "dikdörtgen": "./IsaretDiliVideo/harfler/d/dikdörtgen.mp4",
    "dikilmek": "./IsaretDiliVideo/harfler/d/dikilmek.mp4",
    "dikiş": "./IsaretDiliVideo/harfler/d/dikiş.mp4",
    "dikkat": "./IsaretDiliVideo/harfler/d/dikkat.mp4",
    "dikmek": "./IsaretDiliVideo/harfler/d/dikmek.mp4",
    "dil": "./IsaretDiliVideo/harfler/d/dil.mp4",
    "dilekçe": "./IsaretDiliVideo/harfler/d/dilekçe.mp4",
    "dilemek": "./IsaretDiliVideo/harfler/d/dilemek.mp4",
    "din": "./IsaretDiliVideo/harfler/d/din.mp4",
    "dinlemek": "./IsaretDiliVideo/harfler/d/dinlemek.mp4",
    "dinlenmek": "./IsaretDiliVideo/harfler/d/dinlenmek.mp4",
    "diploma": "./IsaretDiliVideo/harfler/d/diploma.mp4",
    "direkt": "./IsaretDiliVideo/harfler/d/direkt.mp4",
    "disko": "./IsaretDiliVideo/harfler/d/disko.mp4",
    "diz": "./IsaretDiliVideo/harfler/d/diz.mp4",
    "dizi": "./IsaretDiliVideo/harfler/d/dizi.mp4",
    "diğer": "./IsaretDiliVideo/harfler/d/diğer.mp4",
    "diş": "./IsaretDiliVideo/harfler/d/diş.mp4",
    "doktor": "./IsaretDiliVideo/harfler/d/doktor.mp4",
    "dokunmak": "./IsaretDiliVideo/harfler/d/dokunmak.mp4",
    "dokunmatik": "./IsaretDiliVideo/harfler/d/dokunmatik.mp4",
    "dolandırmak": "./IsaretDiliVideo/harfler/d/dolandırmak.mp4",
    "dolap": "./IsaretDiliVideo/harfler/d/dolap.mp4",
    "dolar": "./IsaretDiliVideo/harfler/d/dolar.mp4",
    "dolaşmak": "./IsaretDiliVideo/harfler/d/dolaşmak.mp4",
    "doldurmak": "./IsaretDiliVideo/harfler/d/doldurmak.mp4",
    "dolma": "./IsaretDiliVideo/harfler/d/dolma.mp4",
    "dolmak": "./IsaretDiliVideo/harfler/d/dolmak.mp4",
    "dolmuş": "./IsaretDiliVideo/harfler/d/dolmuş.mp4",
    "dolu": "./IsaretDiliVideo/harfler/d/dolu.mp4",
    "domates": "./IsaretDiliVideo/harfler/d/domates.mp4",
    "dondurma": "./IsaretDiliVideo/harfler/d/dondurma.mp4",
    "dost": "./IsaretDiliVideo/harfler/d/dost.mp4",
    "dosya": "./IsaretDiliVideo/harfler/d/dosya.mp4",
    "doymak": "./IsaretDiliVideo/harfler/d/doymak.mp4",
    "doğal": "./IsaretDiliVideo/harfler/d/doğal.mp4",
    "doğalgaz": "./IsaretDiliVideo/harfler/d/doğalgaz.mp4",
    "doğmak": "./IsaretDiliVideo/harfler/d/doğmak.mp4",
    "doğru": "./IsaretDiliVideo/harfler/d/doğru.mp4",
    "doğu": "./IsaretDiliVideo/harfler/d/doğu.mp4",
    "doğum": "./IsaretDiliVideo/harfler/d/doğum.mp4",
    "dua": "./IsaretDiliVideo/harfler/d/dua.mp4",
    "dudak": "./IsaretDiliVideo/harfler/d/dudak.mp4",
    "duman": "./IsaretDiliVideo/harfler/d/duman.mp4",
    "durak": "./IsaretDiliVideo/harfler/d/durak.mp4",
    "durdurmak": "./IsaretDiliVideo/harfler/d/durdurmak.mp4",
    "durmak": "./IsaretDiliVideo/harfler/d/durmak.mp4",
    "duvar": "./IsaretDiliVideo/harfler/d/duvar.mp4",
    "duygulanmak": "./IsaretDiliVideo/harfler/d/duygulanmak.mp4",
    "duymak": "./IsaretDiliVideo/harfler/d/duymak.mp4",
    "dökmek": "./IsaretDiliVideo/harfler/d/dökmek.mp4",
    "döner": "./IsaretDiliVideo/harfler/d/döner.mp4",
    "dönmek": "./IsaretDiliVideo/harfler/d/dönmek.mp4",
    "dönüş": "./IsaretDiliVideo/harfler/d/dönüş.mp4",
    "dönüştürmek": "./IsaretDiliVideo/harfler/d/dönüştürmek.mp4",
    "dövmek": "./IsaretDiliVideo/harfler/d/dövmek.mp4",
    "dükkan": "./IsaretDiliVideo/harfler/d/dükkan.mp4",
    "dün": "./IsaretDiliVideo/harfler/d/dün.mp4",
    "dünya": "./IsaretDiliVideo/harfler/d/dünya.mp4",
    "düz": "./IsaretDiliVideo/harfler/d/düz.mp4",
    "düzelmek": "./IsaretDiliVideo/harfler/d/düzelmek.mp4",
    "düzeltme": "./IsaretDiliVideo/harfler/d/düzeltme.mp4",
    "düzeltmek": "./IsaretDiliVideo/harfler/d/düzeltmek.mp4",
    "düzenlemek": "./IsaretDiliVideo/harfler/d/düzenlemek.mp4",
    "düğme": "./IsaretDiliVideo/harfler/d/düğme.mp4",
    "düğün": "./IsaretDiliVideo/harfler/d/düğün.mp4",
    "düşman": "./IsaretDiliVideo/harfler/d/düşman.mp4",
    "düşmek": "./IsaretDiliVideo/harfler/d/düşmek.mp4",
    "düşük": "./IsaretDiliVideo/harfler/d/düşük.mp4",
    "düşünce": "./IsaretDiliVideo/harfler/d/düşünce.mp4",
    "düşünmek": "./IsaretDiliVideo/harfler/d/düşünmek.mp4",
    "dış": "./IsaretDiliVideo/harfler/d/dış.mp4",
    "dışarı": "./IsaretDiliVideo/harfler/d/dışarı.mp4",

    "ebe": "./IsaretDiliVideo/harfler/e/ebe.mp4",
    "efendi": "./IsaretDiliVideo/harfler/e/efendi.mp4",
    "ehliyet": "./IsaretDiliVideo/harfler/e/ehliyet.mp4",
    "ekim": "./IsaretDiliVideo/harfler/e/ekim.mp4",
    "ekip": "./IsaretDiliVideo/harfler/e/ekip.mp4",
    "ekmek": "./IsaretDiliVideo/harfler/e/ekmek.mp4",
    "ekonomi": "./IsaretDiliVideo/harfler/e/ekonomi.mp4",
    "ekonomik": "./IsaretDiliVideo/harfler/e/ekonomik.mp4",
    "ekran": "./IsaretDiliVideo/harfler/e/ekran.mp4",
    "eksi": "./IsaretDiliVideo/harfler/e/eksi.mp4",
    "eksik": "./IsaretDiliVideo/harfler/e/eksik.mp4",
    "ekşi": "./IsaretDiliVideo/harfler/e/ekşi.mp4",
    "el": "./IsaretDiliVideo/harfler/e/el.mp4",
    "elbise": "./IsaretDiliVideo/harfler/e/elbise.mp4",
    "eldiven": "./IsaretDiliVideo/harfler/e/eldiven.mp4",
    "elektrik": "./IsaretDiliVideo/harfler/e/elektrik.mp4",
    "elektronik": "./IsaretDiliVideo/harfler/e/elektronik.mp4",
    "elemek": "./IsaretDiliVideo/harfler/e/elemek.mp4",
    "elhamdülillah": "./IsaretDiliVideo/harfler/e/elhamdülillah.mp4",
    "ellemek": "./IsaretDiliVideo/harfler/e/ellemek.mp4",
    "elma": "./IsaretDiliVideo/harfler/e/elma.mp4",
    "emek": "./IsaretDiliVideo/harfler/e/emek.mp4",
    "emekli": "./IsaretDiliVideo/harfler/e/emekli.mp4",
    "emin": "./IsaretDiliVideo/harfler/e/emin.mp4",
    "emir": "./IsaretDiliVideo/harfler/e/emir.mp4",
    "emmek": "./IsaretDiliVideo/harfler/e/emmek.mp4",
    "emniyet": "./IsaretDiliVideo/harfler/e/emniyet.mp4",
    "emretmek": "./IsaretDiliVideo/harfler/e/emretmek.mp4",
    "emzik": "./IsaretDiliVideo/harfler/e/emzik.mp4",
    "emzirmek": "./IsaretDiliVideo/harfler/e/emzirmek.mp4",
    "en": "./IsaretDiliVideo/harfler/e/en.mp4",
    "enayi": "./IsaretDiliVideo/harfler/e/enayi.mp4",
    "endişeli": "./IsaretDiliVideo/harfler/e/endişeli.mp4",
    "engel": "./IsaretDiliVideo/harfler/e/engel.mp4",
    "engellemek": "./IsaretDiliVideo/harfler/e/engellemek.mp4",
    "engelli": "./IsaretDiliVideo/harfler/e/engelli.mp4",
    "enişte": "./IsaretDiliVideo/harfler/e/enişte.mp4",
    "erik": "./IsaretDiliVideo/harfler/e/erik.mp4",
    "erişte": "./IsaretDiliVideo/harfler/e/erişte.mp4",
    "erkek": "./IsaretDiliVideo/harfler/e/erkek.mp4",
    "erken": "./IsaretDiliVideo/harfler/e/erken.mp4",
    "ermenistan": "./IsaretDiliVideo/harfler/e/ermenistan.mp4",
    "ertelemek": "./IsaretDiliVideo/harfler/e/ertelemek.mp4",
    "ertelenmek": "./IsaretDiliVideo/harfler/e/ertelenmek.mp4",
    "eski": "./IsaretDiliVideo/harfler/e/eski.mp4",
    "espri": "./IsaretDiliVideo/harfler/e/espri.mp4",
    "et": "./IsaretDiliVideo/harfler/e/et.mp4",
    "etek": "./IsaretDiliVideo/harfler/e/etek.mp4",
    "etkilemek": "./IsaretDiliVideo/harfler/e/etkilemek.mp4",
    "etraf": "./IsaretDiliVideo/harfler/e/etraf.mp4",
    "ev": "./IsaretDiliVideo/harfler/e/ev.mp4",
    "evet": "./IsaretDiliVideo/harfler/e/evet.mp4",
    "evlenmek": "./IsaretDiliVideo/harfler/e/evlenmek.mp4",
    "evli": "./IsaretDiliVideo/harfler/e/evli.mp4",
    "evlilik": "./IsaretDiliVideo/harfler/e/evlilik.mp4",
    "eylem": "./IsaretDiliVideo/harfler/e/eylem.mp4",
    "eylül": "./IsaretDiliVideo/harfler/e/eylül.mp4",
    "ezan": "./IsaretDiliVideo/harfler/e/ezan.mp4",
    "ezber": "./IsaretDiliVideo/harfler/e/ezber.mp4",
    "ezberlemek": "./IsaretDiliVideo/harfler/e/ezberlemek.mp4",
    "ezilmek": "./IsaretDiliVideo/harfler/e/ezilmek.mp4",
    "eziyet": "./IsaretDiliVideo/harfler/e/eziyet.mp4",
    "ezmek": "./IsaretDiliVideo/harfler/e/ezmek.mp4",
    "eğer": "./IsaretDiliVideo/harfler/e/eğer.mp4",
    "eğitim": "./IsaretDiliVideo/harfler/e/eğitim.mp4",
    "eğitmek": "./IsaretDiliVideo/harfler/e/eğitmek.mp4",
    "eğlence": "./IsaretDiliVideo/harfler/e/eğlence.mp4",
    "eğlenmek": "./IsaretDiliVideo/harfler/e/eğlenmek.mp4",
    "eğmek": "./IsaretDiliVideo/harfler/e/eğmek.mp4",
    "eş": "./IsaretDiliVideo/harfler/e/eş.mp4",
    "eşit": "./IsaretDiliVideo/harfler/e/eşit.mp4",
    "eşofman": "./IsaretDiliVideo/harfler/e/eşofman.mp4",
    "eşya": "./IsaretDiliVideo/harfler/e/eşya.mp4",

    "faaliyet": "./IsaretDiliVideo/harfler/f/faaliyet.mp4",
    "fabrika": "./IsaretDiliVideo/harfler/f/fabrika.mp4",
    "fakir": "./IsaretDiliVideo/harfler/f/fakir.mp4",
    "falan": "./IsaretDiliVideo/harfler/f/falan.mp4",
    "fare": "./IsaretDiliVideo/harfler/f/fare.mp4",
    "fark": "./IsaretDiliVideo/harfler/f/fark.mp4",
    "farketmek": "./IsaretDiliVideo/harfler/f/farketmek.mp4",
    "farklı": "./IsaretDiliVideo/harfler/f/farklı.mp4",
    "fasulye": "./IsaretDiliVideo/harfler/f/fasulye.mp4",
    "fatura": "./IsaretDiliVideo/harfler/f/fatura.mp4",
    "favori": "./IsaretDiliVideo/harfler/f/favori.mp4",
    "fayda": "./IsaretDiliVideo/harfler/f/fayda.mp4",
    "fazla": "./IsaretDiliVideo/harfler/f/fazla.mp4",
    "federasyon": "./IsaretDiliVideo/harfler/f/federasyon.mp4",
    "felç": "./IsaretDiliVideo/harfler/f/felç.mp4",
    "fena": "./IsaretDiliVideo/harfler/f/fena.mp4",
    "ferahlamak": "./IsaretDiliVideo/harfler/f/ferahlamak.mp4",
    "festival": "./IsaretDiliVideo/harfler/f/festival.mp4",
    "fikir": "./IsaretDiliVideo/harfler/f/fikir.mp4",
    "film": "./IsaretDiliVideo/harfler/f/film.mp4",
    "final": "./IsaretDiliVideo/harfler/f/final.mp4",
    "firma": "./IsaretDiliVideo/harfler/f/firma.mp4",
    "fitness": "./IsaretDiliVideo/harfler/f/fitness.mp4",
    "fiş": "./IsaretDiliVideo/harfler/f/fiş.mp4",
    "flört": "./IsaretDiliVideo/harfler/f/flört.mp4",
    "flüt": "./IsaretDiliVideo/harfler/f/flüt.mp4",
    "folklor": "./IsaretDiliVideo/harfler/f/folklor.mp4",
    "fotokopi": "./IsaretDiliVideo/harfler/f/fotokopi.mp4",
    "fotoğraf çekmek": "./IsaretDiliVideo/harfler/f/fotoğraf çekmek.mp4",
    "fotoğraf": "./IsaretDiliVideo/harfler/f/fotoğraf.mp4",
    "fren": "./IsaretDiliVideo/harfler/f/fren.mp4",
    "fuar": "./IsaretDiliVideo/harfler/f/fuar.mp4",
    "futbol": "./IsaretDiliVideo/harfler/f/futbol.mp4",
    "fındık": "./IsaretDiliVideo/harfler/f/fındık.mp4",
    "fırlatmak": "./IsaretDiliVideo/harfler/f/fırlatmak.mp4",
    "fırça": "./IsaretDiliVideo/harfler/f/fırça.mp4",
    "fırın": "./IsaretDiliVideo/harfler/f/fırın.mp4",

    "galiba": "./IsaretDiliVideo/harfler/g/galiba.mp4",
    "garanti": "./IsaretDiliVideo/harfler/g/garanti.mp4",
    "gavur": "./IsaretDiliVideo/harfler/g/gavur.mp4",
    "gazete": "./IsaretDiliVideo/harfler/g/gazete.mp4",
    "gece": "./IsaretDiliVideo/harfler/g/gece.mp4",
    "gecikmek": "./IsaretDiliVideo/harfler/g/gecikmek.mp4",
    "gelecek": "./IsaretDiliVideo/harfler/g/gelecek.mp4",
    "gelenek": "./IsaretDiliVideo/harfler/g/gelenek.mp4",
    "geleneksel": "./IsaretDiliVideo/harfler/g/geleneksel.mp4",
    "gelin": "./IsaretDiliVideo/harfler/g/gelin.mp4",
    "gelişmek": "./IsaretDiliVideo/harfler/g/gelişmek.mp4",
    "gelmek": "./IsaretDiliVideo/harfler/g/gelmek.mp4",
    "gemi": "./IsaretDiliVideo/harfler/g/gemi.mp4",
    "genel": "./IsaretDiliVideo/harfler/g/genel.mp4",
    "genetik": "./IsaretDiliVideo/harfler/g/genetik.mp4",
    "geniş": "./IsaretDiliVideo/harfler/g/geniş.mp4",
    "genç": "./IsaretDiliVideo/harfler/g/genç.mp4",
    "geometri": "./IsaretDiliVideo/harfler/g/geometri.mp4",
    "gerek": "./IsaretDiliVideo/harfler/g/gerek.mp4",
    "gerekmek": "./IsaretDiliVideo/harfler/g/gerekmek.mp4",
    "geri": "./IsaretDiliVideo/harfler/g/geri.mp4",
    "gerçek": "./IsaretDiliVideo/harfler/g/gerçek.mp4",
    "getirmek": "./IsaretDiliVideo/harfler/g/getirmek.mp4",
    "geveze": "./IsaretDiliVideo/harfler/g/geveze.mp4",
    "gezdirmek": "./IsaretDiliVideo/harfler/g/gezdirmek.mp4",
    "gezmek": "./IsaretDiliVideo/harfler/g/gezmek.mp4",
    "geç": "./IsaretDiliVideo/harfler/g/geç.mp4",
    "geçit": "./IsaretDiliVideo/harfler/g/geçit.mp4",
    "geçmek": "./IsaretDiliVideo/harfler/g/geçmek.mp4",
    "geçmiş": "./IsaretDiliVideo/harfler/g/geçmiş.mp4",
    "gibi": "./IsaretDiliVideo/harfler/g/gibi.mp4",
    "giriş": "./IsaretDiliVideo/harfler/g/giriş.mp4",
    "girmek": "./IsaretDiliVideo/harfler/g/girmek.mp4",
    "gitar": "./IsaretDiliVideo/harfler/g/gitar.mp4",
    "gitmek": "./IsaretDiliVideo/harfler/g/gitmek.mp4",
    "giyim": "./IsaretDiliVideo/harfler/g/giyim.mp4",
    "giymek": "./IsaretDiliVideo/harfler/g/giymek.mp4",
    "giysi": "./IsaretDiliVideo/harfler/g/giysi.mp4",
    "gizli": "./IsaretDiliVideo/harfler/g/gizli.mp4",
    "gol": "./IsaretDiliVideo/harfler/g/gol.mp4",
    "grafik": "./IsaretDiliVideo/harfler/g/grafik.mp4",
    "gram": "./IsaretDiliVideo/harfler/g/gram.mp4",
    "grup": "./IsaretDiliVideo/harfler/g/grup.mp4",
    "gururlanmak": "./IsaretDiliVideo/harfler/g/gururlanmak.mp4",
    "göndermek": "./IsaretDiliVideo/harfler/g/göndermek.mp4",
    "gönül": "./IsaretDiliVideo/harfler/g/gönül.mp4",
    "göre": "./IsaretDiliVideo/harfler/g/göre.mp4",
    "görev": "./IsaretDiliVideo/harfler/g/görev.mp4",
    "görmek": "./IsaretDiliVideo/harfler/g/görmek.mp4",
    "görsel": "./IsaretDiliVideo/harfler/g/görsel.mp4",
    "görüntü": "./IsaretDiliVideo/harfler/g/görüntü.mp4",
    "görüşmek": "./IsaretDiliVideo/harfler/g/görüşmek.mp4",
    "göstermek": "./IsaretDiliVideo/harfler/g/göstermek.mp4",
    "götürmek": "./IsaretDiliVideo/harfler/g/götürmek.mp4",
    "gövde": "./IsaretDiliVideo/harfler/g/gövde.mp4",
    "göz": "./IsaretDiliVideo/harfler/g/göz.mp4",
    "gözlük": "./IsaretDiliVideo/harfler/g/gözlük.mp4",
    "göçmen": "./IsaretDiliVideo/harfler/g/göçmen.mp4",
    "göğüs": "./IsaretDiliVideo/harfler/g/göğüs.mp4",
    "gül": "./IsaretDiliVideo/harfler/g/gül.mp4",
    "güldürmek": "./IsaretDiliVideo/harfler/g/güldürmek.mp4",
    "gülmek": "./IsaretDiliVideo/harfler/g/gülmek.mp4",
    "gülümsemek": "./IsaretDiliVideo/harfler/g/gülümsemek.mp4",
    "gümüş": "./IsaretDiliVideo/harfler/g/gümüş.mp4",
    "gün": "./IsaretDiliVideo/harfler/g/gün.mp4",
    "günah": "./IsaretDiliVideo/harfler/g/günah.mp4",
    "gündüz": "./IsaretDiliVideo/harfler/g/gündüz.mp4",
    "güneş": "./IsaretDiliVideo/harfler/g/güneş.mp4",
    "günlük": "./IsaretDiliVideo/harfler/g/günlük.mp4",
    "güreş": "./IsaretDiliVideo/harfler/g/güreş.mp4",
    "gürültü": "./IsaretDiliVideo/harfler/g/gürültü.mp4",
    "güven": "./IsaretDiliVideo/harfler/g/güven.mp4",
    "güvenlik": "./IsaretDiliVideo/harfler/g/güvenlik.mp4",
    "güvenmek": "./IsaretDiliVideo/harfler/g/güvenmek.mp4",
    "güç": "./IsaretDiliVideo/harfler/g/güç.mp4",
    "güçlü": "./IsaretDiliVideo/harfler/g/güçlü.mp4",

    "haber": "./IsaretDiliVideo/harfler/h/haber.mp4",
    "haberleşmek": "./IsaretDiliVideo/harfler/h/haberleşmek.mp4",
    "hacı": "./IsaretDiliVideo/harfler/h/hacı.mp4",
    "hafif": "./IsaretDiliVideo/harfler/h/hafif.mp4",
    "hafta": "./IsaretDiliVideo/harfler/h/hafta.mp4",
    "hafıza": "./IsaretDiliVideo/harfler/h/hafıza.mp4",
    "hak": "./IsaretDiliVideo/harfler/h/hak.mp4",
    "hakim": "./IsaretDiliVideo/harfler/h/hakim.mp4",
    "haklı": "./IsaretDiliVideo/harfler/h/haklı.mp4",
    "hala": "./IsaretDiliVideo/harfler/h/hala.mp4",
    "halk": "./IsaretDiliVideo/harfler/h/halk.mp4",
    "hamam": "./IsaretDiliVideo/harfler/h/hamam.mp4",
    "hamburger": "./IsaretDiliVideo/harfler/h/hamburger.mp4",
    "hamile": "./IsaretDiliVideo/harfler/h/hamile.mp4",
    "hamur": "./IsaretDiliVideo/harfler/h/hamur.mp4",
    "hangi": "./IsaretDiliVideo/harfler/h/hangi.mp4",
    "hap": "./IsaretDiliVideo/harfler/h/hap.mp4",
    "hapis": "./IsaretDiliVideo/harfler/h/hapis.mp4",
    "haram": "./IsaretDiliVideo/harfler/h/haram.mp4",
    "harcamak": "./IsaretDiliVideo/harfler/h/harcamak.mp4",
    "hareket": "./IsaretDiliVideo/harfler/h/hareket.mp4",
    "harika": "./IsaretDiliVideo/harfler/h/harika.mp4",
    "hasta": "./IsaretDiliVideo/harfler/h/hasta.mp4",
    "hastane": "./IsaretDiliVideo/harfler/h/hastane.mp4",
    "hata": "./IsaretDiliVideo/harfler/h/hata.mp4",
    "hatıra": "./IsaretDiliVideo/harfler/h/hatıra.mp4",
    "hatırlamak": "./IsaretDiliVideo/harfler/h/hatırlamak.mp4",
    "hava": "./IsaretDiliVideo/harfler/h/hava.mp4",
    "havalı": "./IsaretDiliVideo/harfler/h/havalı.mp4",
    "havuz": "./IsaretDiliVideo/harfler/h/havuz.mp4",
    "hayal etmek": "./IsaretDiliVideo/harfler/h/hayal etmek.mp4",
    "hayal": "./IsaretDiliVideo/harfler/h/hayal.mp4",
    "hayat": "./IsaretDiliVideo/harfler/h/hayat.mp4",
    "hayran kalmak": "./IsaretDiliVideo/harfler/h/hayran kalmak.mp4",
    "hayran": "./IsaretDiliVideo/harfler/h/hayran.mp4",
    "hayvan": "./IsaretDiliVideo/harfler/h/hayvan.mp4",
    "hayır": "./IsaretDiliVideo/harfler/h/hayır.mp4",
    "haziran": "./IsaretDiliVideo/harfler/h/haziran.mp4",
    "hazır": "./IsaretDiliVideo/harfler/h/hazır.mp4",
    "hazırlamak": "./IsaretDiliVideo/harfler/h/hazırlamak.mp4",
    "hazırlık": "./IsaretDiliVideo/harfler/h/hazırlık.mp4",
    "hedef": "./IsaretDiliVideo/harfler/h/hedef.mp4",
    "hediye": "./IsaretDiliVideo/harfler/h/hediye.mp4",
    "helikopter": "./IsaretDiliVideo/harfler/h/helikopter.mp4",
    "hem": "./IsaretDiliVideo/harfler/h/hem.mp4",
    "hemen": "./IsaretDiliVideo/harfler/h/hemen.mp4",
    "hemşire": "./IsaretDiliVideo/harfler/h/hemşire.mp4",
    "hentbol": "./IsaretDiliVideo/harfler/h/hentbol.mp4",
    "hep": "./IsaretDiliVideo/harfler/h/hep.mp4",
    "hepsi": "./IsaretDiliVideo/harfler/h/hepsi.mp4",
    "her şey": "./IsaretDiliVideo/harfler/h/her şey.mp4",
    "her": "./IsaretDiliVideo/harfler/h/her.mp4",
    "herkes": "./IsaretDiliVideo/harfler/h/herkes.mp4",
    "hesap": "./IsaretDiliVideo/harfler/h/hesap.mp4",
    "hesaplamak": "./IsaretDiliVideo/harfler/h/hesaplamak.mp4",
    "heves": "./IsaretDiliVideo/harfler/h/heves.mp4",
    "heveslenmek": "./IsaretDiliVideo/harfler/h/heveslenmek.mp4",
    "hey": "./IsaretDiliVideo/harfler/h/hey.mp4",
    "heykel": "./IsaretDiliVideo/harfler/h/heykel.mp4",
    "hikaye": "./IsaretDiliVideo/harfler/h/hikaye.mp4",
    "hile": "./IsaretDiliVideo/harfler/h/hile.mp4",
    "his": "./IsaretDiliVideo/harfler/h/his.mp4",
    "hissetmek": "./IsaretDiliVideo/harfler/h/hissetmek.mp4",
    "hizmet": "./IsaretDiliVideo/harfler/h/hizmet.mp4",
    "hiç": "./IsaretDiliVideo/harfler/h/hiç.mp4",
    "hobi": "./IsaretDiliVideo/harfler/h/hobi.mp4",
    "hoca": "./IsaretDiliVideo/harfler/h/hoca.mp4",
    "hoparlör": "./IsaretDiliVideo/harfler/h/hoparlör.mp4",
    "hoş": "./IsaretDiliVideo/harfler/h/hoş.mp4",
    "hristiyan": "./IsaretDiliVideo/harfler/h/hristiyan.mp4",
    "hurma": "./IsaretDiliVideo/harfler/h/hurma.mp4",
    "hükümet": "./IsaretDiliVideo/harfler/h/hükümet.mp4",
    "hırsız": "./IsaretDiliVideo/harfler/h/hırsız.mp4",
    "hız": "./IsaretDiliVideo/harfler/h/hız.mp4",

    "ızgara": "./IsaretDiliVideo/harfler/ı/ızgara.mp4",
    "ışık": "./IsaretDiliVideo/harfler/ı/ışık.mp4",

    "icat": "./IsaretDiliVideo/harfler/i/icat.mp4",
    "icra": "./IsaretDiliVideo/harfler/i/icra.mp4",
    "idare etmek": "./IsaretDiliVideo/harfler/i/idare etmek.mp4",
    "idare": "./IsaretDiliVideo/harfler/i/idare.mp4",
    "idman": "./IsaretDiliVideo/harfler/i/idman.mp4",
    "ifade etmek": "./IsaretDiliVideo/harfler/i/ifade etmek.mp4",
    "ifade": "./IsaretDiliVideo/harfler/i/ifade.mp4",
    "iflas etmek": "./IsaretDiliVideo/harfler/i/iflas etmek.mp4",
    "iftira": "./IsaretDiliVideo/harfler/i/iftira.mp4",
    "ihtiyar": "./IsaretDiliVideo/harfler/i/ihtiyar.mp4",
    "ihtiyaç": "./IsaretDiliVideo/harfler/i/ihtiyaç.mp4",
    "iki": "./IsaretDiliVideo/harfler/i/iki.mp4",
    "ikinci": "./IsaretDiliVideo/harfler/i/ikinci.mp4",
    "ikisi": "./IsaretDiliVideo/harfler/i/ikisi.mp4",
    "ikna etmek": "./IsaretDiliVideo/harfler/i/ikna etmek.mp4",
    "iktidarsızlık": "./IsaretDiliVideo/harfler/i/iktidarsızlık.mp4",
    "il": "./IsaretDiliVideo/harfler/i/il.mp4",
    "ilaç": "./IsaretDiliVideo/harfler/i/ilaç.mp4",
    "ileri": "./IsaretDiliVideo/harfler/i/ileri.mp4",
    "ilerlemek": "./IsaretDiliVideo/harfler/i/ilerlemek.mp4",
    "iletişim": "./IsaretDiliVideo/harfler/i/iletişim.mp4",
    "iletmek": "./IsaretDiliVideo/harfler/i/iletmek.mp4",
    "ilgi": "./IsaretDiliVideo/harfler/i/ilgi.mp4",
    "ilgilenmek": "./IsaretDiliVideo/harfler/i/ilgilenmek.mp4",
    "ilginç": "./IsaretDiliVideo/harfler/i/ilginç.mp4",
    "ilk defa": "./IsaretDiliVideo/harfler/i/ilk defa.mp4",
    "ilk": "./IsaretDiliVideo/harfler/i/ilk.mp4",
    "ilkokul": "./IsaretDiliVideo/harfler/i/ilkokul.mp4",
    "ilköğretim": "./IsaretDiliVideo/harfler/i/ilköğretim.mp4",
    "ilçe": "./IsaretDiliVideo/harfler/i/ilçe.mp4",
    "iman": "./IsaretDiliVideo/harfler/i/iman.mp4",
    "imkansız": "./IsaretDiliVideo/harfler/i/imkansız.mp4",
    "imza": "./IsaretDiliVideo/harfler/i/imza.mp4",
    "imzalamak": "./IsaretDiliVideo/harfler/i/imzalamak.mp4",
    "inanmak": "./IsaretDiliVideo/harfler/i/inanmak.mp4",
    "ince": "./IsaretDiliVideo/harfler/i/ince.mp4",
    "indirim": "./IsaretDiliVideo/harfler/i/indirim.mp4",
    "indirmek": "./IsaretDiliVideo/harfler/i/indirmek.mp4",
    "inek": "./IsaretDiliVideo/harfler/i/inek.mp4",
    "ingilizce": "./IsaretDiliVideo/harfler/i/ingilizce.mp4",
    "inmek": "./IsaretDiliVideo/harfler/i/inmek.mp4",
    "insan": "./IsaretDiliVideo/harfler/i/insan.mp4",
    "internet": "./IsaretDiliVideo/harfler/i/internet.mp4",
    "intikam": "./IsaretDiliVideo/harfler/i/intikam.mp4",
    "inşa": "./IsaretDiliVideo/harfler/i/inşa.mp4",
    "inşaat": "./IsaretDiliVideo/harfler/i/inşaat.mp4",
    "inşallah": "./IsaretDiliVideo/harfler/i/inşallah.mp4",
    "ip": "./IsaretDiliVideo/harfler/i/ip.mp4",
    "isim": "./IsaretDiliVideo/harfler/i/isim.mp4",
    "islam": "./IsaretDiliVideo/harfler/i/islam.mp4",
    "istek": "./IsaretDiliVideo/harfler/i/istek.mp4",
    "istemek": "./IsaretDiliVideo/harfler/i/istemek.mp4",
    "istifa etmek": "./IsaretDiliVideo/harfler/i/istifa etmek.mp4",
    "istifa": "./IsaretDiliVideo/harfler/i/istifa.mp4",
    "isyan etmek": "./IsaretDiliVideo/harfler/i/isyan etmek.mp4",
    "itibaren": "./IsaretDiliVideo/harfler/i/itibaren.mp4",
    "itmek": "./IsaretDiliVideo/harfler/i/itmek.mp4",
    "iyi": "./IsaretDiliVideo/harfler/i/iyi.mp4",
    "iyileşmek": "./IsaretDiliVideo/harfler/i/iyileşmek.mp4",
    "iz": "./IsaretDiliVideo/harfler/i/iz.mp4",
    "izin vermek": "./IsaretDiliVideo/harfler/i/izin vermek.mp4",
    "izin": "./IsaretDiliVideo/harfler/i/izin.mp4",
    "izlemek": "./IsaretDiliVideo/harfler/i/izlemek.mp4",
    "iç": "./IsaretDiliVideo/harfler/i/iç.mp4",
    "için": "./IsaretDiliVideo/harfler/i/için.mp4",
    "içirmek": "./IsaretDiliVideo/harfler/i/içirmek.mp4",
    "içki": "./IsaretDiliVideo/harfler/i/içki.mp4",
    "içmek": "./IsaretDiliVideo/harfler/i/içmek.mp4",
    "iğne": "./IsaretDiliVideo/harfler/i/iğne.mp4",
    "iğrenç": "./IsaretDiliVideo/harfler/i/iğrenç.mp4",
    "iş": "./IsaretDiliVideo/harfler/i/iş.mp4",
    "işaret": "./IsaretDiliVideo/harfler/i/işaret.mp4",
    "işaretleşmek": "./IsaretDiliVideo/harfler/i/işaretleşmek.mp4",
    "işitme engelli": "./IsaretDiliVideo/harfler/i/işitme engelli.mp4",
    "işitmek": "./IsaretDiliVideo/harfler/i/işitmek.mp4",
    "işsiz": "./IsaretDiliVideo/harfler/i/işsiz.mp4",
    "işte": "./IsaretDiliVideo/harfler/i/işte.mp4",
    "işçi": "./IsaretDiliVideo/harfler/i/işçi.mp4",

    "jandarma": "./IsaretDiliVideo/harfler/j/jandarma.mp4",
    "japon": "./IsaretDiliVideo/harfler/j/japon.mp4",
    "judo": "./IsaretDiliVideo/harfler/j/judo.mp4",

    "kaba": "./IsaretDiliVideo/harfler/k/kaba.mp4",
    "kabahat": "./IsaretDiliVideo/harfler/k/kabahat.mp4",
    "kablo": "./IsaretDiliVideo/harfler/k/kablo.mp4",
    "kabul etmek": "./IsaretDiliVideo/harfler/k/kabul etmek.mp4",
    "kabul": "./IsaretDiliVideo/harfler/k/kabul.mp4",
    "kadar": "./IsaretDiliVideo/harfler/k/kadar.mp4",
    "kadayıf": "./IsaretDiliVideo/harfler/k/kadayıf.mp4",
    "kader": "./IsaretDiliVideo/harfler/k/kader.mp4",
    "kadın": "./IsaretDiliVideo/harfler/k/kadın.mp4",
    "kafa": "./IsaretDiliVideo/harfler/k/kafa.mp4",
    "kafe": "./IsaretDiliVideo/harfler/k/kafe.mp4",
    "kahkaha": "./IsaretDiliVideo/harfler/k/kahkaha.mp4",
    "kahretmek": "./IsaretDiliVideo/harfler/k/kahretmek.mp4",
    "kahvaltı": "./IsaretDiliVideo/harfler/k/kahvaltı.mp4",
    "kahve": "./IsaretDiliVideo/harfler/k/kahve.mp4",
    "kahverengi": "./IsaretDiliVideo/harfler/k/kahverengi.mp4",
    "kalabalık": "./IsaretDiliVideo/harfler/k/kalabalık.mp4",
    "kaldırmak": "./IsaretDiliVideo/harfler/k/kaldırmak.mp4",
    "kale": "./IsaretDiliVideo/harfler/k/kale.mp4",
    "kalem": "./IsaretDiliVideo/harfler/k/kalem.mp4",
    "kalkmak": "./IsaretDiliVideo/harfler/k/kalkmak.mp4",
    "kalmak": "./IsaretDiliVideo/harfler/k/kalmak.mp4",
    "kalp": "./IsaretDiliVideo/harfler/k/kalp.mp4",
    "kalın": "./IsaretDiliVideo/harfler/k/kalın.mp4",
    "kamera": "./IsaretDiliVideo/harfler/k/kamera.mp4",
    "kamp": "./IsaretDiliVideo/harfler/k/kamp.mp4",
    "kamyon": "./IsaretDiliVideo/harfler/k/kamyon.mp4",
    "kan": "./IsaretDiliVideo/harfler/k/kan.mp4",
    "kandırmak": "./IsaretDiliVideo/harfler/k/kandırmak.mp4",
    "kanun": "./IsaretDiliVideo/harfler/k/kanun.mp4",
    "kapak": "./IsaretDiliVideo/harfler/k/kapak.mp4",
    "kapalı": "./IsaretDiliVideo/harfler/k/kapalı.mp4",
    "kapanmak": "./IsaretDiliVideo/harfler/k/kapanmak.mp4",
    "kapatmak": "./IsaretDiliVideo/harfler/k/kapatmak.mp4",
    "kaptan": "./IsaretDiliVideo/harfler/k/kaptan.mp4",
    "kapı": "./IsaretDiliVideo/harfler/k/kapı.mp4",
    "kar": "./IsaretDiliVideo/harfler/k/kar.mp4",
    "kara": "./IsaretDiliVideo/harfler/k/kara.mp4",
    "karaciğer": "./IsaretDiliVideo/harfler/k/karaciğer.mp4",
    "karakol": "./IsaretDiliVideo/harfler/k/karakol.mp4",
    "karanlık": "./IsaretDiliVideo/harfler/k/karanlık.mp4",
    "karar vermek": "./IsaretDiliVideo/harfler/k/karar vermek.mp4",
    "karar": "./IsaretDiliVideo/harfler/k/karar.mp4",
    "karate": "./IsaretDiliVideo/harfler/k/karate.mp4",
    "kardeş": "./IsaretDiliVideo/harfler/k/kardeş.mp4",
    "kare": "./IsaretDiliVideo/harfler/k/kare.mp4",
    "karne": "./IsaretDiliVideo/harfler/k/karne.mp4",
    "kart": "./IsaretDiliVideo/harfler/k/kart.mp4",
    "kartal": "./IsaretDiliVideo/harfler/k/kartal.mp4",
    "karyola": "./IsaretDiliVideo/harfler/k/karyola.mp4",
    "karın": "./IsaretDiliVideo/harfler/k/karın.mp4",
    "karışmak": "./IsaretDiliVideo/harfler/k/karışmak.mp4",
    "karıştırmak": "./IsaretDiliVideo/harfler/k/karıştırmak.mp4",
    "karışık": "./IsaretDiliVideo/harfler/k/karışık.mp4",
    "karşı": "./IsaretDiliVideo/harfler/k/karşı.mp4",
    "karşılaşmak": "./IsaretDiliVideo/harfler/k/karşılaşmak.mp4",
    "kasetçalar": "./IsaretDiliVideo/harfler/k/kasetçalar.mp4",
    "kasım": "./IsaretDiliVideo/harfler/k/kasım.mp4",
    "kat": "./IsaretDiliVideo/harfler/k/kat.mp4",
    "katil": "./IsaretDiliVideo/harfler/k/katil.mp4",
    "katlanmak": "./IsaretDiliVideo/harfler/k/katlanmak.mp4",
    "katılmak": "./IsaretDiliVideo/harfler/k/katılmak.mp4",
    "kavga etmek": "./IsaretDiliVideo/harfler/k/kavga etmek.mp4",
    "kavga": "./IsaretDiliVideo/harfler/k/kavga.mp4",
    "kaybetmek": "./IsaretDiliVideo/harfler/k/kaybetmek.mp4",
    "kaybolmak": "./IsaretDiliVideo/harfler/k/kaybolmak.mp4",
    "kaynak": "./IsaretDiliVideo/harfler/k/kaynak.mp4",
    "kaynana": "./IsaretDiliVideo/harfler/k/kaynana.mp4",
    "kayınvalide": "./IsaretDiliVideo/harfler/k/kayınvalide.mp4",
    "kayıp": "./IsaretDiliVideo/harfler/k/kayıp.mp4",
    "kaza": "./IsaretDiliVideo/harfler/k/kaza.mp4",
    "kazanmak": "./IsaretDiliVideo/harfler/k/kazanmak.mp4",
    "kazmak": "./IsaretDiliVideo/harfler/k/kazmak.mp4",
    "kaçak": "./IsaretDiliVideo/harfler/k/kaçak.mp4",
    "kaçmak": "./IsaretDiliVideo/harfler/k/kaçmak.mp4",
    "kaçırmak": "./IsaretDiliVideo/harfler/k/kaçırmak.mp4",
    "kağıt": "./IsaretDiliVideo/harfler/k/kağıt.mp4",
    "kaşık": "./IsaretDiliVideo/harfler/k/kaşık.mp4",
    "kaşıntı": "./IsaretDiliVideo/harfler/k/kaşıntı.mp4",
    "kedi": "./IsaretDiliVideo/harfler/k/kedi.mp4",
    "kefil": "./IsaretDiliVideo/harfler/k/kefil.mp4",
    "kel": "./IsaretDiliVideo/harfler/k/kel.mp4",
    "kelime": "./IsaretDiliVideo/harfler/k/kelime.mp4",
    "kemer": "./IsaretDiliVideo/harfler/k/kemer.mp4",
    "kemik": "./IsaretDiliVideo/harfler/k/kemik.mp4",
    "kenara çekmek": "./IsaretDiliVideo/harfler/k/kenara çekmek.mp4",
    "kendi": "./IsaretDiliVideo/harfler/k/kendi.mp4",
    "kesin": "./IsaretDiliVideo/harfler/k/kesin.mp4",
    "kesmek": "./IsaretDiliVideo/harfler/k/kesmek.mp4",
    "kestirmek": "./IsaretDiliVideo/harfler/k/kestirmek.mp4",
    "keyif": "./IsaretDiliVideo/harfler/k/keyif.mp4",
    "keşke": "./IsaretDiliVideo/harfler/k/keşke.mp4",
    "kibar": "./IsaretDiliVideo/harfler/k/kibar.mp4",
    "kibrit": "./IsaretDiliVideo/harfler/k/kibrit.mp4",
    "kilim": "./IsaretDiliVideo/harfler/k/kilim.mp4",
    "kilise": "./IsaretDiliVideo/harfler/k/kilise.mp4",
    "kilitlemek": "./IsaretDiliVideo/harfler/k/kilitlemek.mp4",
    "kilo": "./IsaretDiliVideo/harfler/k/kilo.mp4",
    "kilometre": "./IsaretDiliVideo/harfler/k/kilometre.mp4",
    "kim": "./IsaretDiliVideo/harfler/k/kim.mp4",
    "kimse": "./IsaretDiliVideo/harfler/k/kimse.mp4",
    "kimya": "./IsaretDiliVideo/harfler/k/kimya.mp4",
    "kira": "./IsaretDiliVideo/harfler/k/kira.mp4",
    "kitap": "./IsaretDiliVideo/harfler/k/kitap.mp4",
    "kişi": "./IsaretDiliVideo/harfler/k/kişi.mp4",
    "klavye": "./IsaretDiliVideo/harfler/k/klavye.mp4",
    "klima": "./IsaretDiliVideo/harfler/k/klima.mp4",
    "koalisyon": "./IsaretDiliVideo/harfler/k/koalisyon.mp4",
    "koca": "./IsaretDiliVideo/harfler/k/koca.mp4",
    "kocaman": "./IsaretDiliVideo/harfler/k/kocaman.mp4",
    "koda": "./IsaretDiliVideo/harfler/k/koda.mp4",
    "koklamak": "./IsaretDiliVideo/harfler/k/koklamak.mp4",
    "kokmak": "./IsaretDiliVideo/harfler/k/kokmak.mp4",
    "koku": "./IsaretDiliVideo/harfler/k/koku.mp4",
    "kol": "./IsaretDiliVideo/harfler/k/kol.mp4",
    "kola": "./IsaretDiliVideo/harfler/k/kola.mp4",
    "kolay": "./IsaretDiliVideo/harfler/k/kolay.mp4",
    "koltuk": "./IsaretDiliVideo/harfler/k/koltuk.mp4",
    "komedi": "./IsaretDiliVideo/harfler/k/komedi.mp4",
    "komik": "./IsaretDiliVideo/harfler/k/komik.mp4",
    "komutan": "./IsaretDiliVideo/harfler/k/komutan.mp4",
    "komünist": "./IsaretDiliVideo/harfler/k/komünist.mp4",
    "komşu": "./IsaretDiliVideo/harfler/k/komşu.mp4",
    "kontrol etmek": "./IsaretDiliVideo/harfler/k/kontrol etmek.mp4",
    "kontrol": "./IsaretDiliVideo/harfler/k/kontrol.mp4",
    "konu": "./IsaretDiliVideo/harfler/k/konu.mp4",
    "konuşan": "./IsaretDiliVideo/harfler/k/konuşan.mp4",
    "konuşmak": "./IsaretDiliVideo/harfler/k/konuşmak.mp4",
    "konvoy": "./IsaretDiliVideo/harfler/k/konvoy.mp4",
    "kopmak": "./IsaretDiliVideo/harfler/k/kopmak.mp4",
    "kopya": "./IsaretDiliVideo/harfler/k/kopya.mp4",
    "kopyalama": "./IsaretDiliVideo/harfler/k/kopyalama.mp4",
    "kopyalamak": "./IsaretDiliVideo/harfler/k/kopyalamak.mp4",
    "korkmak": "./IsaretDiliVideo/harfler/k/korkmak.mp4",
    "korku": "./IsaretDiliVideo/harfler/k/korku.mp4",
    "korna": "./IsaretDiliVideo/harfler/k/korna.mp4",
    "korumak": "./IsaretDiliVideo/harfler/k/korumak.mp4",
    "kovmak": "./IsaretDiliVideo/harfler/k/kovmak.mp4",
    "koymak": "./IsaretDiliVideo/harfler/k/koymak.mp4",
    "koşmak": "./IsaretDiliVideo/harfler/k/koşmak.mp4",
    "kral": "./IsaretDiliVideo/harfler/k/kral.mp4",
    "kredi çekmek": "./IsaretDiliVideo/harfler/k/kredi çekmek.mp4",
    "kredi": "./IsaretDiliVideo/harfler/k/kredi.mp4",
    "krem": "./IsaretDiliVideo/harfler/k/krem.mp4",
    "kriz": "./IsaretDiliVideo/harfler/k/kriz.mp4",
    "kuaför": "./IsaretDiliVideo/harfler/k/kuaför.mp4",
    "kucaklamak": "./IsaretDiliVideo/harfler/k/kucaklamak.mp4",
    "kulaklık": "./IsaretDiliVideo/harfler/k/kulaklık.mp4",
    "kum": "./IsaretDiliVideo/harfler/k/kum.mp4",
    "kumanda": "./IsaretDiliVideo/harfler/k/kumanda.mp4",
    "kumar": "./IsaretDiliVideo/harfler/k/kumar.mp4",
    "kumaş": "./IsaretDiliVideo/harfler/k/kumaş.mp4",
    "kumpir": "./IsaretDiliVideo/harfler/k/kumpir.mp4",
    "kura": "./IsaretDiliVideo/harfler/k/kura.mp4",
    "kural": "./IsaretDiliVideo/harfler/k/kural.mp4",
    "kurban": "./IsaretDiliVideo/harfler/k/kurban.mp4",
    "kurmak": "./IsaretDiliVideo/harfler/k/kurmak.mp4",
    "kurnaz": "./IsaretDiliVideo/harfler/k/kurnaz.mp4",
    "kurs": "./IsaretDiliVideo/harfler/k/kurs.mp4",
    "kurt": "./IsaretDiliVideo/harfler/k/kurt.mp4",
    "kurtarma": "./IsaretDiliVideo/harfler/k/kurtarma.mp4",
    "kurtarmak": "./IsaretDiliVideo/harfler/k/kurtarmak.mp4",
    "kurtulmak": "./IsaretDiliVideo/harfler/k/kurtulmak.mp4",
    "kurul": "./IsaretDiliVideo/harfler/k/kurul.mp4",
    "kurulmak": "./IsaretDiliVideo/harfler/k/kurulmak.mp4",
    "kurum": "./IsaretDiliVideo/harfler/k/kurum.mp4",
    "kusmak": "./IsaretDiliVideo/harfler/k/kusmak.mp4",
    "kusur": "./IsaretDiliVideo/harfler/k/kusur.mp4",
    "kutu": "./IsaretDiliVideo/harfler/k/kutu.mp4",
    "kuvvet": "./IsaretDiliVideo/harfler/k/kuvvet.mp4",
    "kuzen": "./IsaretDiliVideo/harfler/k/kuzen.mp4",
    "kuş": "./IsaretDiliVideo/harfler/k/kuş.mp4",
    "köfte": "./IsaretDiliVideo/harfler/k/köfte.mp4",
    "köpek": "./IsaretDiliVideo/harfler/k/köpek.mp4",
    "köprü": "./IsaretDiliVideo/harfler/k/köprü.mp4",
    "kör": "./IsaretDiliVideo/harfler/k/kör.mp4",
    "kötü": "./IsaretDiliVideo/harfler/k/kötü.mp4",
    "köy": "./IsaretDiliVideo/harfler/k/köy.mp4",
    "küfür": "./IsaretDiliVideo/harfler/k/küfür.mp4",
    "kültür": "./IsaretDiliVideo/harfler/k/kültür.mp4",
    "küpe": "./IsaretDiliVideo/harfler/k/küpe.mp4",
    "kürek": "./IsaretDiliVideo/harfler/k/kürek.mp4",
    "kürt": "./IsaretDiliVideo/harfler/k/kürt.mp4",
    "küçük": "./IsaretDiliVideo/harfler/k/küçük.mp4",
    "küçülmek": "./IsaretDiliVideo/harfler/k/küçülmek.mp4",
    "küçültmek": "./IsaretDiliVideo/harfler/k/küçültmek.mp4",
    "kılıç": "./IsaretDiliVideo/harfler/k/kılıç.mp4",
    "kına": "./IsaretDiliVideo/harfler/k/kına.mp4",
    "kınama": "./IsaretDiliVideo/harfler/k/kınama.mp4",
    "kırmak": "./IsaretDiliVideo/harfler/k/kırmak.mp4",
    "kırmızı": "./IsaretDiliVideo/harfler/k/kırmızı.mp4",
    "kırpmak": "./IsaretDiliVideo/harfler/k/kırpmak.mp4",
    "kırılmak": "./IsaretDiliVideo/harfler/k/kırılmak.mp4",
    "kıskanmak": "./IsaretDiliVideo/harfler/k/kıskanmak.mp4",
    "kıskanç": "./IsaretDiliVideo/harfler/k/kıskanç.mp4",
    "kısmet": "./IsaretDiliVideo/harfler/k/kısmet.mp4",
    "kıyafet": "./IsaretDiliVideo/harfler/k/kıyafet.mp4",
    "kıymak": "./IsaretDiliVideo/harfler/k/kıymak.mp4",
    "kız": "./IsaretDiliVideo/harfler/k/kız.mp4",
    "kızmak": "./IsaretDiliVideo/harfler/k/kızmak.mp4",
    "kış": "./IsaretDiliVideo/harfler/k/kış.mp4",

    "laf": "./IsaretDiliVideo/harfler/l/laf.mp4",
    "lamba": "./IsaretDiliVideo/harfler/l/lamba.mp4",
    "laptop": "./IsaretDiliVideo/harfler/l/laptop.mp4",
    "lazım": "./IsaretDiliVideo/harfler/l/lazım.mp4",
    "lezzet": "./IsaretDiliVideo/harfler/l/lezzet.mp4",
    "lezzetli": "./IsaretDiliVideo/harfler/l/lezzetli.mp4",
    "lira": "./IsaretDiliVideo/harfler/l/lira.mp4",
    "lise": "./IsaretDiliVideo/harfler/l/lise.mp4",
    "logo": "./IsaretDiliVideo/harfler/l/logo.mp4",
    "lokal": "./IsaretDiliVideo/harfler/l/lokal.mp4",
    "lokanta": "./IsaretDiliVideo/harfler/l/lokanta.mp4",
    "lütfen": "./IsaretDiliVideo/harfler/l/lütfen.mp4",
    "lüzum": "./IsaretDiliVideo/harfler/l/lüzum.mp4"

}

letter_dict = {
    "a": "./IsaretDiliVideo/alfabe/a.mp4",
    "b": "./IsaretDiliVideo/alfabe/b.mp4",
    "c": "./IsaretDiliVideo/alfabe/c.mp4",
    "ç": "./IsaretDiliVideo/alfabe/ç.mp4",
    "d": "./IsaretDiliVideo/alfabe/d.mp4",
    "e": "./IsaretDiliVideo/alfabe/e.mp4",
    "f": "./IsaretDiliVideo/alfabe/f.mp4",
    "g": "./IsaretDiliVideo/alfabe/g.mp4",
    "ğ": "./IsaretDiliVideo/alfabe/ğ.mp4",
    "h": "./IsaretDiliVideo/alfabe/h.mp4",
    "ı": "./IsaretDiliVideo/alfabe/ı.mp4",
    "i": "./IsaretDiliVideo/alfabe/i.mp4",
    "j": "./IsaretDiliVideo/alfabe/j.mp4",
    "k": "./IsaretDiliVideo/alfabe/k.mp4",
    "l": "./IsaretDiliVideo/alfabe/l.mp4",
    "m": "./IsaretDiliVideo/alfabe/m.mp4",
    "n": "./IsaretDiliVideo/alfabe/n.mp4",
    "o": "./IsaretDiliVideo/alfabe/o.mp4",
    "ö": "./IsaretDiliVideo/alfabe/ö.mp4",
    "p": "./IsaretDiliVideo/alfabe/p.mp4",
    "r": "./IsaretDiliVideo/alfabe/r.mp4",
    "s": "./IsaretDiliVideo/alfabe/s.mp4",
    "ş": "./IsaretDiliVideo/alfabe/ş.mp4",
    "t": "./IsaretDiliVideo/alfabe/t.mp4",
    "u": "./IsaretDiliVideo/alfabe/u.mp4",
    "ü": "./IsaretDiliVideo/alfabe/ü.mp4",
    "v": "./IsaretDiliVideo/alfabe/v.mp4",
    "y": "./IsaretDiliVideo/alfabe/y.mp4",
    "z": "./IsaretDiliVideo/alfabe/z.mp4"
}

number_dict = {
    "zero": "./IsaretDiliVideo/sayılarsayilar/sıfır.gif",
    "one": "./IsaretDiliVideo/sayılarsayilar/bir.gif",
    "two": "./IsaretDiliVideo/sayılar/iki.gif",
    "three": "./IsaretDiliVideo/sayılar/üç.gif",
    "four": "./IsaretDiliVideo/sayılar/dört.gif",
    "five": "./IsaretDiliVideo/sayılar/beş.gif",
    "six": "./IsaretDiliVideo/sayılar/altı.gif",
    "seven": "./IsaretDiliVideo/sayılar/yedi.gif",
    "eight": "./IsaretDiliVideo/sayılar/sekiz.gif",
    "nine": "./IsaretDiliVideo/sayılar/dokuz.gif",
    "ten": "./IsaretDiliVideo/sayılar/on.gif",
    "eleven": "./IsaretDiliVideo/sayılar/on-bir.gif",
    "twelve": "./IsaretDiliVideo/sayılar/on-iki.gif",
    "thirteen": "./IsaretDiliVideo/sayılar/on-üç.gif",
    "fourteen": "./IsaretDiliVideo/sayılar/on-dört.gif",
    "fifteen": "./IsaretDiliVideo/sayılar/on-beş.gif",
    "sixteen": "./IsaretDiliVideo/sayılar/on-altı.gif",
    "seventeen": "./IsaretDiliVideo/sayılar/on-yedi.gif",
    "eightteen": "./IsaretDiliVideo/sayılar/on-sekiz.gif",
    "nineteen": "./IsaretDiliVideo/sayılar/on-dokuz.gif",
    "twenty": "./IsaretDiliVideo/sayılar/yirmi.gif",
    "thirty": "./IsaretDiliVideo/sayılar/otuz.gif",
    "forty": "./IsaretDiliVideo/sayılar/kırk.gif",
    "fifty": "./IsaretDiliVideo/sayılar/elli.gif",
    "sixty": "./IsaretDiliVideo/sayılar/altmış.gif",
    "seventy": "./IsaretDiliVideo/sayılar/yetmiş.gif",
    "eighty": "./IsaretDiliVideo/sayılar/seksen.gif",
    "ninety": "./IsaretDiliVideo/sayılar/doksan.gif",
    "hundred": "./IsaretDiliVideo/sayılar/yüz.gif",
    "thousand": "./IsaretDiliVideo/sayılar/bin.gif",
    "million": "./IsaretDiliVideo/sayılar/milyon.gif",
    "billion": "./IsaretDiliVideo/sayılar/milyar.gif",
}

# Video oynatma işlemini kontrol etmek için bir değişken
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
