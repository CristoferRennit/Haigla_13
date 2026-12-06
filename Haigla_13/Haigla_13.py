# Töö 2.3 - Tekstimäng: Haigla 13
# Mängu nimi: Haigla 13 - Viimane öö
# Kirjeldus: Õudusteemaline tekstimäng, kus mängija peab mahajäetud haiglast eluga põgenema.
# Mäng sisaldab valikuid, mõistatusi, elupunkte ja mitut erinevat lõppu.

import random

def mängi():

    # Mängu sissejuhatus
    print("========================================")
    print("        HAIGLA 13 - VIIMANE ÖÖ")
    print("========================================")

    print("Tere tulemast õudusmängu Haigla 13 - Viimane öö!")
    print("Sinu eesmärk on mahajäätud haiglast eluga põgeneda.")

    # Mängija nimi
    while True:
        nimi = input("Sisesta mängija: ").strip().capitalize()
        if nimi == "":
            print("Sa ei sisestanud nime! Proovi uuesti.")
        elif nimi.isdigit():
            print("Nimi ei tohi olla ainult number! Proovi uuesti.")
        else:
            break

    print(f"\nTere, {nimi}! ")
    print("Sinu otsused määravad, kas sa suudad haiglast eluga põgeneda või mitte.")

    # Mängija elud
    elud = 3  
    print(f"Sul on, {elud} elu!")

    # Esimene stseen
    print("\nSa ärkad tundmatu haigla pimedas ja jahedas palatis.")
    print("Sa kuuled, et koridorist tulevad kellegi sammud sinu palati poole.")

    # Esimene valik
    print("\nMida sa teed?")
    print("1. Lähed koridori")
    print("2. Võtad taskulambi ja uurid palatit")
    print("3. Proovid ventilatsiooni kaudu põgeneda")

    while True:
     valik1 = input("Sisesta oma valik (1/2/3): ").strip()
     if valik1 == "1":
         print("\nLäksid koridori.")

         sündmus = random.randint(1, 2)

         if sündmus == 1:
             print("Sa sattusid koletisega kokku!")
             elud = elud - 1
             print(f"Sa kaotasid ühe elu. Sul on nüüd {elud} elu alles.")

             if elud <= 0:
                    print("\nSul said kõik elud otsa!")
                    print("\nMÄNG LÄBI – SA EI PÄÄSENUD HAIGLAST!")
                    raise SystemExit
         else:
             print("Koridor on tühi. Sul õnnestus märkamatult edasi liikuda.")
         break
     elif valik1 == "2":
         print("\nSa võtad taskulambi ja uurid palatit.")
         print("Sa leidsid kolm eset: roostes võtme, patsienditoimiku ja raadiosaatja.")
         break
     elif valik1 == "3":
         print("\nSa proovid ventilatsiooni kaudu põgeneda.")
         print("Šaht on kitsas ja pime. Kuuled kusagilt kummalist heli...")

         sündmus = random.randint(1, 3)
         if sündmus == 1:
             print("\nJärsku ilmub ventilatsioonišahti koletis!")
             print("Koletis haarab sinust kinni ja sa saad vigastada.")
             elud = elud - 1        
             print(f"Sa kaotasid ühe elu. Sul on nüüd {elud} elu alles.")

             if elud <= 0:
                print("\nSul said kõik elud otsa!")
                print("\nMÄNG LÄBI – SA EI PÄÄSENUD HAIGLAST!")
                raise SystemExit

         elif sündmus == 2:
             print("\nLeiad ventilatsioonišahtist väikese ravimikarbi.")

             if elud < 3:
                 elud = elud + 1
                 print(f"Sa said ühe elu juurde. Sul on nüüd {elud} elu alles.")
             else:
                 print("Sul on juba maksimaalne elu. Sul on nüüd 3 elu alles.")
         else:
             print("\nMärkad ventilatsioonišahtis vana metallist luuki.")
             print("Avad selle ja leiad salajase läbipääsu.")
             print("Pääsed tagasi haigla koridori ilma vigastusteta.")
         break
     else:
         print("\nVigane valik! Palun sisesta 1, 2 või 3.")

    # Eseme valik
    kaasas = ""

    if valik1 == "2":
        print("\nMillise eseme sa kaasa võtad?")
        print("1. Roostes võti")
        print("2. Patsienditoimik")
        print("3. Raadiosaatja")

        while True:
            ese = input("Sisesta oma valik (1/2/3): ").strip()

            if ese == "1":
                kaasas = "roostes võti"
                print("\nSa võtsid roostes võtme.")
                break
            elif ese == "2":
                kaasas = "patsienditoimik"
                print("\nSa võtsid patsienditoimiku.")
                break
            elif ese == "3":
                kaasas = "raadiosaatja"
                print("\nSa võtsid raadiosaatja.")
                break
            else:
                print("Vigane valik! Palun sisesta 1, 2 või 3.")

    külastatud = []
    while True:
        # Koridori lõpp
        print("\nSa jõuad pika ja pimeda koridori lõppu.")
        print("Sinu ees on kolm salapärast ust.")
        print("1. Operatsioonisaal")
        print("2. Turvaruum")
        print("3. Kelder")


        while True:
            valik2 = input("Sisesta oma valik (1/2/3): ").strip()

            if valik2 not in ["1", "2", "3"]:
                print("Vigane valik! Palun sisesta 1, 2 või 3.")

            elif valik2 in külastatud:
                print("Sa oled selle ukse juba avanud. Palun vali teine uks.")
            else:
                külastatud.append(valik2)

                if valik2 == "1":
                    print("\nSa valisid operatsioonisaali.")
                    break
                elif valik2 == "2":
                    print("\nSa valisid turvaruumi.")
                    break
                elif valik2 == "3":
                    print("\nSa valisid keldri.")
                    print("Keldrist kostab kummalist sosinat.")
                    print("\nMida sa teed?")
                    print("1. Lähed sosina suunas.")
                    print("2. Uurid vana metallkappi.")
                    print("3. Otsid väljapääsu.")

                    while True:
                        valik5 = input("Sisesta oma valik (1/2/3): ").strip()
                        if valik5 in ["1", "2", "3"]:
                            break
                        else:
                            print("Vigane valik! Palun sisesta 1, 2 või 3.")
                    break

        # Kelder
        if valik2 == "3":
            if valik5 =="1":
                print("\nLähed sosina suunas.")
                print("Pimedusest ilmub välja tundmatu patsient!")
                print("Patsient jookseb sinu poole ja ründab sind.")
                elud = elud - 1
                print(f"Kaotasid ühe elu. Sul on nüüd {elud} elu alles.")
                if elud <= 0:
                    print("\nSul said kõik elud otsa!")
                    print("\nMÄNG LÄBI – SA EI PÄÄSENUD HAIGLAST!")
                    raise SystemExit
            elif valik5 =="2":
                print("\nHakkad vana metallkappi uurima.")
                print("Kapi seest leiad haigla personalikaardi.")
                print("Kaardile on kirjutatud: SALAJANE LABOR – LIGIPÄÄS LUBATUD.")
                sündmus = random.randint(1, 3)
                if sündmus == 1:
                    print("Leidsid kapist ravimi!")
                    if elud < 3:
                        elud = elud + 1
                        print(f"Sa said ühe elu juurde. Sul on nüüd {elud} elu alles.")
                    else:
                        print("Sul on juba maksimaalne elu. Sul on nüüd 3 elu alles.")
                elif sündmus == 2:
                    print("Kapi tagant hüppab välja koletis ja ründab sind!")
                    elud = elud - 1
                    print(f"Kaotasid ühe elu. Sul on nüüd {elud} elu alles.")
                    if elud <= 0:
                        print("\nSul said kõik elud otsa!")
                        print("\nMÄNG LÄBI – SA EI PÄÄSENUD HAIGLAST!")
                        raise SystemExit
                else:
                    print("Kapp on tühi. Sa ei leia midagi kasulikku.")
            elif valik5 =="3":
                print("\nHakkad keldrist väljapääsu otsima.")
                print("Leiad vana hooldusukse, mis viib haigla sisehoovi.")
                print("Uks on lahti! Sa jooksed kiiresti välja.")
                print("\nLÕPP: EDUKAS PÕGENEMINE")
                print("Sul õnnestus haiglast eluga pääseda!")
                raise SystemExit

        # Operatsioonisaal
        if valik2 == "1":
            print("\nOperatsioonisaali keskel on verine ja hirmuäratav laud.")
            print("Sa märkad toa nurgas esmaabikappi ja samal ajal kuuled kummalist hingamist.")
    
            print("\nMida sa teed?")
            print("1. Avad esmaabikapi ja otsid ravimeid.")
            print("2. Peidad ennast operatsioonilaua alla.")
            print("3. Põgened operatsioonisaalist.")

            while True:
                valik3 = input("Sisesta oma valik (1/2/3): ").strip()
                if valik3 == "1":
                    print("\nSa avad esmaabikapi ja leiad mõned ravimid.")

                    if elud < 3:
                        elud = elud + 1
                        print(f"Sa said ühe elu juurde. Sul on nüüd {elud} elu alles.")
                    else:
                        print("Sul on juba maksimaalne elu. Sul on nüüd 3 elu alles.")
                    break
                elif valik3 == "2":
                    print("\nSa peidad ennast operatsioonilaua alla ja koletis ei leia sind.")
                    print("Sa jääd ellu!")
                    break
                elif valik3 == "3":
                    print("\nSa põgened operatsioonisaalist, kuid koletis jälitab sind.")
                    elud = elud - 1
                    print(f"Sa kaotasid ühe elu. Sul on nüüd {elud} elu alles.")
                    if elud <= 0:
                        print("\nSul said kõik elud otsa!")
                        print("\nMÄNG LÄBI – SA EI PÄÄSENUD HAIGLAST!")
                        raise SystemExit
                    break
                else:
                    print("Vigane valik! Palun sisesta 1, 2 või 3.")

        # Turvaruum
        if valik2 == "2":
            print("\nSa jõuad turvaruumiukse juurde, kuid see on lukus.")

            if kaasas == "roostes võti":
                print("Sa avad roostes võtmega ukse ja sisened turvaruumi.")
                print("\nRuumi nurgas märkad vana arvutit.")
                print("Ekraanile ilmub salapärane mõistatus...")
                print("Ma käin sinuga kõikjal kaasas, kuid pimeduses mind ei näe. Mis ma olen?")

                katsed = 0

                while katsed < 3:
                    vastus = input("Mõistatuse vastus: ").strip().lower()

                    if vastus == "vari":
                        print("Õige vastus! Arvuti avab salajase ukse.")
                        print("\nSa astud läbi salajase ukse.")
                        print("Selle taga asub mahajäätud salajane labor.")
                        print("Seintel on patsiendifotod ja vanad katsetulemused.")
                        print("Ühel laual märkad toimikut numbriga 013.")
                        print("\nKas uurid toimikut?")
                        print("1. Avad toimiku ja loed selle läbi.")
                        print("2. Jätad toimiku rahule ja uurid laborit.")

                        while True:
                            valik4 = input("Sisesta oma valik (1/2): ").strip()
                            if valik4 in ["1", "2"]:
                                break
                            else:
                                print("Vigane valik! Palun sisesta 1 või 2.")
                        if valik4 == "1":
                            print("\nAvad toimiku ja hakkad seda lugema.")
                            print("Patsient 013 oli haigla salajane katseisik.")
                            print("Toimikust selgub, et katsed muutsid patsiendi koletiseks.")
                            print("Viimane sissekanne ütleb: KATSE 013 ON ÄRKVEL!")
                        elif valik4 == "2":
                            print("\nOtsustad toimikut mitte uurida.")
                            print("Laboris kostab järsku vali kolksatus.")
                            print("Sa jooksed laborist välja, kuid koridoris ootab sind koletis.")
                            print("Sa proovid põgeneda, kuid uks on lukus.")
                            print("\nMÄNG LÄBI – KOLETIS SAI SU KÄTTE!")
                            raise SystemExit
                        else:
                            print("Vigane valik! Sa kaotasid väärtuslikku aega.")
                        if valik4 == "1":
                            print("\nSa kuuled selja tagant samme.")
                            print("Patsient 013 seisab labori ukse juures!")
                            print("Ta vaatab sulle otsa ja ütleb: 'Sa ei oleks pidanud seda teadma...'")
                            print("\nLÕPP: SALAJANE TÕDE")
                            print("Sa said teada haigla kõige hirmsama saladuse.")
                            raise SystemExit
                        break
                    else:
                        katsed = katsed + 1
                        print(f"Vale vastus! Katseid kasutatud: {katsed}/3")

                if katsed == 3:
                    print("\nKoletis leidis su üles!")
                    print("Sa proovid põgeneda, kuid kõik väljapääsud on lukustatud.")
                    print("Koletis tirib sind haigla kõige sügavamasse ruumi.")
                    print("Sind pannakse kinni ja sa ei näe enam kunagi päevavalgust.")
                    print("\nLÕPP: IGAVENE VANGISTUS")
                    print("Sa jäid Haiglasse 13 igaveseks.")
                    raise SystemExit

            else:
                print("Sa ei saa ust avada, kuna sul pole roostes võtit.")
                print("Sa pead tagasi pöörduma ja otsima teise tee.")
        if len(külastatud) == 3:
            print("\nOled kõik kolm ruumi läbi uurinud.")
            print("Haigla koridoris ei ole enam kuhugi minna.")
            print("\nLÕPP: HAIGLA SALADUSED")
            print("Sa oled avastanud kõik, mida Haigla 13 peitis.")
            break   

    # Elude kontroll
    if elud <= 0:
        print("\nSul said kõik elud otsa!")
        print("Koletis sai su kätte.")
        print("\nMÄNG LÄBI – SA EI PÄÄSENUD HAIGLAST!")

while True:
    try:
        mängi()
    except SystemExit:
        pass

    uuesti = input("\nKas soovid mängida uuesti? (jah/ei): ").strip().lower()

    if uuesti != "jah":
        print("Aitäh mängimast! Näeme järgmisel korral!")
        break