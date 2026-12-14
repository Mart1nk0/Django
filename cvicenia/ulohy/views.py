from urllib import request

from django.shortcuts import render , HttpResponse
from datetime import date

def ahoj(request):
    return HttpResponse("Ahoj svet")

def o_mne(request):
    kontext = {
        "meno": "MAťťKO",
        "vek": 17,
        "zaluby":["skola", "matematika", "hokej"]
    }
    return render(request, 'ulohy/o_mne.html', kontext)

def rozvrh(request):
    hodiny = [
        {"cislo" :1, "predmet": "Programovanie",},
        {"cislo" :2, "predmet": "Programovanie",},
        {"cislo" :3, "predmet": "Programovanie",},
        {"cislo" :4, "predmet": "Anglicky jazyk",},
        {"cislo" :5, "predmet": "Prax",},
        {"cislo" :6, "predmet": "Prax",},
        {"cislo" :7, "predmet": "Telesná výchova",},
    ]
    return render(request, 'ulohy/rozvrh.html', {'den': "Piatok", 'hodiny': hodiny})

def pozdrav(request):
    meno = request.GET.get('meno', '')  #.get najde a vrati hodnotu prvku s indexom(klucom) meno ak ho nenajde vlozi prazdny string
    return render(request, 'ulohy/pozdrav.html', {'meno': meno})

def sucet(request):
    vysledok = None
    if request.method == 'POST':
        a = int(request.POST['a'])
        b = int(request.POST['b'])
        vysledok = a + b
    return render(request, 'ulohy/sucet.html', {'vysledok': vysledok})







from django.shortcuts import render

def kalkulacka(request):
    a = request.POST.get('a', "")
    b = request.POST.get('b', "")
    operacia = request.POST.get('operacia', "")
    vysledok = None
    chyba = None

    if request.method == 'POST':
        try:
            x, y = float(a), float(b)
            if operacia in ("/", "//", "%") and y == 0:
                chyba = "Nulou sa neda delit"
            elif operacia == "+":
                vysledok = x + y
            elif operacia == "-":
                vysledok = x - y
            elif operacia == "*":
                vysledok = x * y
            elif operacia == "/":
                vysledok = x / y
            elif operacia == "//":
                vysledok = x // y
            elif operacia == "%":
                vysledok = x % y
        except ValueError:
            chyba = "Zadajte cisla"

    return render(request, 'ulohy/kalkulacka.html', {
        'vysledok': vysledok,
        'operacia': operacia,
        'chyba': chyba,
        'a': a,
        'b': b,
    })



from django.shortcuts import render




def bmi(request):
    hmotnost = request.POST.get("hmotnost", "")
    vyska = request.POST.get("vyska", "")
    bmi_hodnota = None
    kategoria = None
    chyba = None

    if request.method == "POST":
        try:
            m = float(hmotnost)
            v = float(vyska) / 100
            if m <= 0 or v <= 0:
                chyba = "Zadaj kladné čísla."
            else:
                bmi_hodnota = round(m / (v ** 2), 1)
                if bmi_hodnota < 18.5:
                    kategoria = "Podváha"
                elif bmi_hodnota < 25:
                    kategoria = "Normálna hmotnosť"
                elif bmi_hodnota < 30:
                    kategoria = "Nadváha"
                else:
                    kategoria = "Obezita"
        except ValueError:
            chyba = "Zadaj platné čísla."

    return render(request, "ulohy/bmi.html", {
        "hmotnost": hmotnost,
        "vyska": vyska,
        "bmi": bmi_hodnota,
        "kategoria": kategoria,
        "chyba": chyba,
    })



from django.shortcuts import render


def cas(request):
    sekundy = request.POST.get("sekundy", "")
    vysledok = None
    chyba = None

    if request.method == "POST":
        try:
            s = int(sekundy)
            if s < 0:
                chyba = "Zadaj nezáporné číslo."
            else:
                hodiny = s // 3600
                minuty = (s % 3600) // 60
                zvysok_sekundy = s % 60

                if hodiny > 0:
                    vysledok = f"{hodiny} h {minuty} min {zvysok_sekundy} s"
                else:
                    vysledok = f"{minuty} min {zvysok_sekundy} s"
        except ValueError:
            chyba = "Zadaj celé číslo."

    return render(request, "ulohy/cas.html", {
        "sekundy": sekundy,
        "vysledok": vysledok,
        "chyba": chyba,
    })



def obdlznik(request):
    obsah = None
    obvod = None
    if request.method == 'POST':
        a = float(request.POST['a'])
        b = float(request.POST['b'])
        obsah = round(a * b, 2)
        obvod = round(2 * (a + b), 2)
    return render(request, 'ulohy/obdlznik.html', {'obsah': obsah, 'obvod': obvod})

def vek(request):
    vek = None
    if request.method == 'POST':
        rok_narodenia = int(request.POST['rok_narodenia'])
        aktualny_rok = date.today().year
        vek = aktualny_rok - rok_narodenia
    return render(request, 'ulohy/vek.html', {'vek': vek})

def index(request):
    return render(request, 'ulohy/index.html')