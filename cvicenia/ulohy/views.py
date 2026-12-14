from django.shortcuts import render, HttpResponse

def ahoj(request):
    return HttpResponse("Ahoj svet!")

def o_mne(request):
    kontext = {
        "meno": "Lukáš",
        "vek": 17,
        "zaluby": ["skola", "matematika", "hokej"],
    
    }
    return render(request, "ulohy/o_mne.html", kontext)

def rozvrh(request):
    hodiny = [
        {"cislo": 1, 'predmet': "Programovanie"},
        {"cislo": 2, 'predmet': "Programovanie"},
        {"cislo": 3, 'predmet': "Programovanie"},
        {"cislo": 4, 'predmet': "Prax"},
        {"cislo": 5, 'predmet': "Prax"},
        {"cislo": 6, 'predmet': "Anglický Jazyk"},
                                                
    ]
    return render(request, 'ulohy/rozvrh.html', {'den' : 'Pondelok', "hodiny" : hodiny})

def pozdrav(request):
     meno = request.GET.get("meno","") # .get nájde a vráti hodnotu prvku s indexom(kľúčom) meno, ak ho nenájde vloží prázdny string
     return render(request, "ulohy/pozdrav.html",{"meno": meno})

def sucet(request):
    vysledok = None
    if request.method == "POST":
        a  = int(request.POST["a"])
        b  = int(request.POST["b"])
        vysledok = a + b
    return render(request, 'ulohy/sucet.html', {"vysledok": vysledok})

def kalkulacka(request):
    vysledok = None
    if request.method == "POST":
        cislo_1  = float(request.POST["cislo_1"])
        cislo_2  = float(request.POST["cislo_2"])
        znamienko = request.POST["znamienko"]
        
        if znamienko == "+":
            vysledok = cislo_1 + cislo_2
        elif znamienko == "-":
            vysledok = cislo_1 - cislo_2
        elif znamienko == "*":
            vysledok = cislo_1 * cislo_2
        elif znamienko == "/":
            if cislo_2 == 0:
                chyba = "neplatne cislo"
            else:
                vysledok = cislo_1 / cislo_2
        elif znamienko == "%":
            if cislo_2 == 0:
                chyba = "neplatne cislo"
            else:
                vysledok = cislo_1 % cislo_2
        else:
            if cislo_2 == 0:
                chyba = "neplatne cislo"
            else:
                vysledok = cislo_1 // cislo_2

    return render(request, 'ulohy/kalkulacka.html', {"vysledok": vysledok} )

def obdlznik(request):
    vysledok = None
    if request.method == "POST":
        strana_a = float(request.POST["strana_a"])
        strana_b = float(request.POST["strana_b"])
        vyber = request.POST["vyber"]
        if vyber == "obsah":
            vysledok = round(strana_a * strana_b, 2)
        else:
            vysledok = round(2*(strana_a + strana_b),2)
    return render(request, 'ulohy/obdlznik.html', {"vysledok": vysledok})



def index(request):

    return render(request, "ulohy/index.html")

def bmi(request):
    BMI = None
    if request.method == "POST":
        vyska  = float(request.POST["vyska"])
        vaha  = float(request.POST["vaha"])

        vyska = vyska / 100

        BMI = vaha / (vyska ** 2)

        BMI = round(BMI, 1)

        if BMI < 18.5:
            kategoria = "Podváha"
        elif 18.5 < BMI < 24.9:
            kategoria = "Normálna hmotnosť"
        elif 25 < BMI < 29.9:
            kategoria = "Nadváha"
        elif 30 < BMI < 34.9:
            kategoria = "Obezita 1. stupňa"
        elif 35 < BMI < 39.9:
            kategoria = "Obezita 2. stupňa"
        elif 40 < BMI:
            kategoria = "Obezita 3. stupňa" 
    return render(request, "ulohy/bmi.html", {"BMI" : BMI, "kategoria" : kategoria})

def cas(request):
    vysledny_cas = None

    if request.method == "POST":
        cas  = float(request.POST["cas"])

        if cas < 60:
           vysledny_cas = f"{cas//60} sekund"
        elif 59 < cas < 3600:
            vysledny_cas = f"{cas//60} minut {cas%60} sekund"
        elif cas > 3600:
            vysledny_cas = f"{cas//3600}hodin {(cas%3600)// 60} minut {(cas//3600)%60} sekund"
        
        return render(request, "ulohy/cas.html", {"vysledny_cas" : vysledny_cas})    

    return render(request, "ulohy/cas.html", {"vysledny_cas" : vysledny_cas})