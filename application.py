import json



class Calendar:
    def __init__(self, cont:list):
        self.cont=cont
        self.tipuri_abonamente=[]
        self.program_personal_lectii=[]
        self.notite_lectii=[]
        self.baza_date_profesori = []

    def update_conturi(self):
        with open("baza_date_conturi.json", "w") as f:
            json.dump(self.cont, f, indent=4)

    def update_orar_profesori(self):
        with open("baza_date_orar_profesori.json", "w") as f:
            json.dump(self.baza_date_profesori, f, indent=4)

    def update_sectiune_notite(self):
        with open("baza_date_notite_lectii.json", "w") as f:
            json.dump(self.notite_lectii, f, indent=4)

    def update_program_personal(self):
        with open("program_personal_lectii.json", "w") as f:
            json.dump(self.program_personal_lectii, f, indent=4)

    def creare_cont(self, email:str, username:str, parola:str):
        """
        Metoda pentru creare cont (updateaza baza de date)
        :param email:
        :param username:
        :param parola:
        :return: none
        """
        if email in self.cont:
            #print("Mail-ul este deja inregistrat")
            return False
        else:
            litera_mare = any(l.isupper() for l in parola)
            litera_mica = any(l.islower() for l in parola)
            numar = any(l.isdigit() for l in parola)
            if not (litera_mare and litera_mica and numar):
                #print("Parola trebuie sa contina cel putin: o litera mare, o litera mica si un numar")
                return False

        self.cont.append({
        "email": email,
        "username": username,
        "parola": parola,
        "ore_abonament": 0
        })
        self.update_conturi()
        return None

    '''def logare_elev(self, email:str, username:str, parola:str):
        """
        Intrare in cont si afisare informatii
        :param email:
        :param username:
        :param parola:
        :return: cont (dict) si program_personal_lectii.json (list)
        """
        return self.cont and self.program_personal_lectii.json'''


    def achizitie_abonament (self, varianta_abonament:int, username:str):
        """
        Selecteaza si cumpara un abonament
        :param varianta_abonament:
        :param username:
        :return: none
        """
        y=0
        for c in self.cont:
            if username == c["username"]:
                if c["ore_abonament"]!=0:
                    return f"Mai aveti din abonament {c['ore_abonament']} ore. Reveniti cand se termina abonamentul"
                else:
                    for tip in self.tipuri_abonamente:
                        for ore in tip["nr_ore"]:
                            if tip == varianta_abonament:
                                #+Trimitere pe pagina de plati
                                ore["ore_abonament"] = varianta_abonament
                                y+=1
                                return True
                            else:
                                #print ("Selectati o varianta din lista de abonamente")
                                return False
        if y==0:
            #print ("Nu s-a gasit acest utilizator, creati un cont pentru a echizitiona un abonament")
            return False
        return None

    def verifica_ore_ramase_abonament(self, username:str):
        """
        Verifica daca mai sunt ore ramase in abonament
        :param username:
        :return: ore_abonament
        """
        if username not in self.cont:
            #print ("Nu exista un cont cu acest username, poti crea unul daca doresti sa achizitionezi un abonament")
            return False

        if self.cont[username]["ore_abonament"] == 0:
            #print ("Abonamentul dvs s-a terminat. Daca doriti sa programati o lectie puteti achizitiona un nou abonament")
            return False
        else:
            return self.cont[username]["ore_abonament"]


    def afisare_progam_personal_saptamanal (self):
        """
        Afisare/accesare program saptamanal
        :return: program_personal_lectii.json (program pe zilele saptamanii, dictionar)
        """
        return self.program_personal_lectii

    def programeaza_lectie(self, cod_profesor:int, username:str):
        """

        :param cod_profesor: cod unic (string)
        :param username: username (string)
        :return: none
        """
        x=0
        for prof in self.baza_date_profesori:
            if cod_profesor == prof["cod_profesor"]:
                x+=1
                if self.cont[username]["ore_abonament"] != 0:
                    print(f'Orarul profesorului {prof["nume_profesor"]} este: {prof["ore_libere"]}')
                    #afisare program profesor
                else:
                    # print ("Pentru a programa o lectie este necesar sa aveti un abonament activ")
                    return False


                while True:
                    zi_selectata = input("Selectati o zi:").lower()
                    if zi_selectata not in prof["ore_libere"][0]:
                        print("Zi invalida.")
                        continue

                    if prof["ore_libere"][0][zi_selectata] >0:
                        prof["ore_libere"][0][zi_selectata] -=1
                        self.program_personal_lectii[zi_selectata] +=1
                        self.cont["username"]["ore_abonament"] -= 1
                        self.update_conturi()
                        self.update_orar_profesori()
                        self.update_program_personal()
                        x+=1

                        #print ("Lectie programata cu succes!")
                        return True

                    else:
                        #print ("Profesorul nu mai are ore libere in ziua selectata, consultati orarul si selectati o alta zi sau anulati actiunea")
                        raspuns = input(
                            "Profesorul nu mai are ore libere. Doriti sa anulati actiunea?"
                        )
                        if raspuns.upper() == "DA":
                            return False
                #progamare dupa orarul profesorului

        if x==0:
            #print ("Codul de profesor este gresit")
            return False
        return None

    def adaugare_notite (self, data_lectiei="ultima lectie", piesa_lucrata="", altele=""):
        """
        Adaugare comentarii pentru lectia realizata, salvare intr-o baza de date: data lectiei (pentru cand sunt notitele) si notitele respective
        :param piesa_lucrata:
        :param data_lectiei:
        :param altele:
        :return: none
        """
        self.notite_lectii.append({
            "data lectiei": data_lectiei,
            "piesa_lucrata": piesa_lucrata,
            "alte notite": altele
        })
        self.update_sectiune_notite()





conturi=[]
calendar2=Calendar(conturi)
calendar1=Calendar(conturi)
calendar2.creare_cont("andreimarin@gmail.com", "dante29", "FFF77f")
calendar1.adaugare_notite("15.03", "Psycho (Muse)", " ")



