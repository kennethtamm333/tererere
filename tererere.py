import random  # Juhuslike arvude ja valikute tegemiseks
import time  # Ajaliste pauside lisamiseks loosimiste vahele


# --- FUNKTSIOONID (abiprogrammid, mida saab korduvalt kasutada) ---

def loo_kaart(voimalikud_arvud):  # Funktsioon ühe 3x3 bingokaardi loomiseks antud arvude hulgast
    arvud = random.sample(voimalikud_arvud, 9)  # Valib mängupallide seast üheksa erinevat juhuslikku arvu
    return [arvud[0:3], arvud[3:6], arvud[6:9]]  # Jagab need 9 arvu kolmeks 3-elemendiliseks reaks (loend loendite sees)


def kuva_kaart(nimi, kaart, loositud):  # Funktsioon mängija kaardi ekraanile joonistamiseks
    print(f"\nMängija {nimi} kaart:")  # Kuvab pealkirja mängija nimega
    for rida in kaart:  # Käib ükshaaval läbi kõik kolm kaardi rida
        rea_vaade = []  # Loob tühja loendi ühe rea kujundatud arvude jaoks
        for arv in rida:  # Käib läbi kõik kolm arvu selles konkreetses reas
            if arv in loositud:  # Kontrollib, kas see arv on juba välja loositud
                rea_vaade.append(f"[{arv:2}]")  # Kui on loositud, paneb selle sulgudesse (:2 hoiab veerud sirged)
            else:  # Kui arv pole veel loositud
                rea_vaade.append(f" {arv:2} ")  # Jätab arvu ilma sulgudeta, lisades külgedele tühikud
        print(" ".join(rea_vaade))  # Ühendab rea arvud tühikutega üheks tekstireaks ja prindib välja


def kas_on_bingo(kaart, loositud):  # Funktsioon, mis kontrollib, kas kaart on täis
    for rida in kaart:  # Võtab ette kaardi read ükshaaval
        for arv in rida:  # Võtab ette iga arvu selles reas
            if arv not in loositud:  # Kui kasvõi üks arv pole veel loositud...
                return False  # ...katkestab kontrolli ja ütleb, et BINGO-t veel pole
    return True  # Kui kõik arvud olid loositud, kinnitab võidu (True)


# --- MÄNGU ETTEVALMISTUS ---

print("Tere tulemast kahe mängija 3x3 Bingosse!")  # Kuvab tervitusteksti
nimi1 = input("Sisesta esimese mängija nimi: ").strip() or "Mängija 1"  # Küsib 1. nime (.strip eemaldab tühikud, 'or' annab vaikimisi nime)
nimi2 = input("Sisesta teise mängija nimi: ").strip() or "Mängija 2"  # Küsib 2. nime (tühjaks jätmisel paneb "Mängija 2")

mangu_pallid = random.sample(range(1, 100), 30)  # Valib vahemikust 1–99 täiesti suvaliselt 30 erinevat arvu selleks mänguks
kaart1 = loo_kaart(mangu_pallid)  # Loob esimesele mängijale 3x3 kaardi nendest suvalistest arvudest
kaart2 = loo_kaart(mangu_pallid)  # Loob teisele mängijale 3x3 kaardi nendest suvalistest arvudest

koik_arvud = list(mangu_pallid)  # Teeb mängupallidest koopia loosimismasina jaoks
random.shuffle(koik_arvud)  # Segab kõik 30 suvalist lotopalli täiesti juhuslikku järjekorda
loositud_arvud = []  # Loob tühja loendi juba loositud arvudele

kuva_kaart(nimi1, kaart1, loositud_arvud)  # Näitab esimese mängija algset kaarti
kuva_kaart(nimi2, kaart2, loositud_arvud)  # Näitab teise mängija algset kaarti
input("\nMängu alustamiseks vajuta ENTER...")  # Peatab programmi ja ootab alustamiseks Enterit


# --- MÄNGU PÕHITSÜKKEL ---

while True:  # Tsükkel kestab seni, kuni kumbki mängija võidab
    uus_arv = koik_arvud.pop()  # Võtab segatud pallide hulgast viimase arvu ja eemaldab selle sealt
    loositud_arvud.append(uus_arv)  # Lisab äsja loositud arvu loositute loendisse

    print(f"\n--- Loosimine #{len(loositud_arvud)} -> Loositi arv: {uus_arv} ---")  # Kuvab loosimise järjekorranumbri ja uue arvu
    kuva_kaart(nimi1, kaart1, loositud_arvud)  # Uuendab ja näitab esimese mängija kaarti
    kuva_kaart(nimi2, kaart2, loositud_arvud)  # Uuendab ja näitab teise mängija kaarti

    bingo1 = kas_on_bingo(kaart1, loositud_arvud)  # Kontrollib, kas esimene mängija sai kaardi täis (True/False)
    bingo2 = kas_on_bingo(kaart2, loositud_arvud)  # Kontrollib, kas teine mängija sai kaardi täis (True/False)

    if bingo1 or bingo2:  # Kui vähemalt ühel mängijal on BINGO käes
        print(f"\n🎉 MÄNG LÄBI ({len(loositud_arvud)} loosimisega)! 🎉")  # Teavitab mängu lõpust ja näitab loosimiste arvu
        if bingo1 and bingo2:  # Kui mõlemad said viimase arvuga BINGO samal ajal
            print(f"VIIK! {nimi1} ja {nimi2} said BINGO samal ajal!")  # Kuulutab välja viigi
        elif bingo1:  # Kui viiki polnud ja esimene mängija võitis
            print(f"VÕITJA ON {nimi1.upper()}!")  # Kuvab 1. mängija nime suurte tähtedega võitjana
        else:  # Kui võitis teine mängija
            print(f"VÕITJA ON {nimi2.upper()}!")  # Kuvab 2. mängija nime suurte tähtedega võitjana
        break  # Katkestab while-tsükli ja lõpetab programmi töö

    time.sleep(0.8)  # Teeb 0,8-sekundilise pausi, et mängu oleks mugav jälgida
