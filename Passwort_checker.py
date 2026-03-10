import re
import math
import json
from datetime import datetime

class PasswortChecker:
    def __init__(self):
        self.passwort = ""
        self.bewertung = {
            "punkte": 0,
            "staerke": "",
            "feedback": [],
            "tipps": []
        }
        
        # Häufige schwache Passwörter
        self.schwarze_liste = [
            "password", "123456", "12345678", "1234", "qwertz", 
            "passwort", "admin", "hallo", "schatz", "himmel"
        ]
        
    def analysieren(self, passwort):
        """Führt alle Sicherheitschecks durch"""
        self.passwort = passwort
        self.bewertung = {
            "punkte": 0,
            "staerke": "",
            "feedback": [],
            "tipps": []
        }
        
        print(f"\n ANALYSE FÜR: {passwort}")
        print("=" * 50)
        
        # Einzelne Checks durchführen
        self.check_laenge()
        self.check_grossbuchstaben()
        self.check_kleinbuchstaben()
        self.check_zahlen()
        self.check_sonderzeichen()
        self.check_schwarze_liste()
        self.check_wiederholungen()
        self.check_sequenzen()
        
        # Gesamtbewertung
        self.bewerten()
        
        return self.bewertung
    
    def check_laenge(self):
        """Prüft die Länge des Passworts"""
        laenge = len(self.passwort)
        
        if laenge >= 12:
            self.bewertung["punkte"] += 3
            self.bewertung["feedback"].append(f" Länge: {laenge} Zeichen (sehr gut)")
        elif laenge >= 8:
            self.bewertung["punkte"] += 2
            self.bewertung["feedback"].append(f" Länge: {laenge} Zeichen (gut)")
        elif laenge >= 6:
            self.bewertung["punkte"] += 1
            self.bewertung["feedback"].append(f" Länge: {laenge} Zeichen (ausreichend)")
            self.bewertung["tipps"].append("Verwende mindestens 8 Zeichen, besser 12+")
        else:
            self.bewertung["feedback"].append(f" Länge: {laenge} Zeichen (zu kurz)")
            self.bewertung["tipps"].append("Dein Passwort ist zu kurz! Mindestens 8 Zeichen")
    
    def check_grossbuchstaben(self):
        """Prüft auf Großbuchstaben"""
        anzahl = len(re.findall(r'[A-Z]', self.passwort))
        
        if anzahl >= 2:
            self.bewertung["punkte"] += 2
            self.bewertung["feedback"].append(f" Großbuchstaben: {anzahl} (sehr gut)")
        elif anzahl >= 1:
            self.bewertung["punkte"] += 1
            self.bewertung["feedback"].append(f" Großbuchstaben: {anzahl}")
        else:
            self.bewertung["feedback"].append(" Keine Großbuchstaben")
            self.bewertung["tipps"].append("Füge Großbuchstaben hinzu (A-Z)")
    
    def check_kleinbuchstaben(self):
        """Prüft auf Kleinbuchstaben"""
        anzahl = len(re.findall(r'[a-z]', self.passwort))
        
        if anzahl >= 2:
            self.bewertung["punkte"] += 1
            self.bewertung["feedback"].append(f" Kleinbuchstaben: {anzahl}")
        elif anzahl >= 1:
            self.bewertung["punkte"] += 0.5
            self.bewertung["feedback"].append(f" Kleinbuchstaben: {anzahl}")
        else:
            self.bewertung["feedback"].append(" Keine Kleinbuchstaben")
            self.bewertung["tipps"].append("Füge Kleinbuchstaben hinzu (a-z)")
    
    def check_zahlen(self):
        """Prüft auf Zahlen"""
        anzahl = len(re.findall(r'[0-9]', self.passwort))
        
        if anzahl >= 2:
            self.bewertung["punkte"] += 2
            self.bewertung["feedback"].append(f" Zahlen: {anzahl} (sehr gut)")
        elif anzahl >= 1:
            self.bewertung["punkte"] += 1
            self.bewertung["feedback"].append(f" Zahlen: {anzahl}")
        else:
            self.bewertung["feedback"].append(" Keine Zahlen")
            self.bewertung["tipps"].append("Füge Zahlen hinzu (0-9)")
    
    def check_sonderzeichen(self):
        """Prüft auf Sonderzeichen"""
        sonderzeichen = "!@#$%^&*()_+-=[]{}|;:,.<>?/~"
        anzahl = len([c for c in self.passwort if c in sonderzeichen])
        
        if anzahl >= 2:
            self.bewertung["punkte"] += 3
            self.bewertung["feedback"].append(f" Sonderzeichen: {anzahl} (sehr gut)")
        elif anzahl >= 1:
            self.bewertung["punkte"] += 2
            self.bewertung["feedback"].append(f" Sonderzeichen: {anzahl}")
        else:
            self.bewertung["feedback"].append(" Keine Sonderzeichen")
            self.bewertung["tipps"].append("Füge Sonderzeichen hinzu (!@#$%...)")
    
    def check_schwarze_liste(self):
        """Prüft ob Passwort in der schwarzen Liste ist"""
        if self.passwort.lower() in self.schwarze_liste:
            self.bewertung["punkte"] -= 5
            self.bewertung["feedback"].append(" Passwort ist zu einfach und unsicher!")
            self.bewertung["tipps"].append("Dieses Passwort ist in der Liste der häufigsten Passwörter!")
    
    def check_wiederholungen(self):
        """Prüft auf wiederholte Zeichen"""
        for i in range(len(self.passwort) - 2):
            if self.passwort[i] == self.passwort[i+1] == self.passwort[i+2]:
                self.bewertung["punkte"] -= 2
                self.bewertung["feedback"].append(f" Wiederholung: '{self.passwort[i]}' 3x hintereinander")
                self.bewertung["tipps"].append("Vermeide Wiederholungen (aaa, 111, ...)")
                break
    
    def check_sequenzen(self):
        """Prüft auf Tastatur-Sequenzen"""
        sequenzen = ["123", "234", "345", "456", "567", "678", "789",
                     "qwe", "asd", "yxc", "zui", "ert", "dfg", "cvb"]
        
        for seq in sequenzen:
            if seq in self.passwort.lower():
                self.bewertung["punkte"] -= 2
                self.bewertung["feedback"].append(f" Tastatur-Sequenz gefunden: '{seq}'")
                self.bewertung["tipps"].append("Vermeide einfache Tastaturmuster (qwertz, 1234, ...)")
                break
    
    def berechne_entropie(self):
        """Berechnet die Passwort-Entropie (theoretische Stärke)"""
        zeichensatz = 0
        
        if re.search(r'[a-z]', self.passwort):
            zeichensatz += 26
        if re.search(r'[A-Z]', self.passwort):
            zeichensatz += 26
        if re.search(r'[0-9]', self.passwort):
            zeichensatz += 10
        if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?/~]', self.passwort):
            zeichensatz += 32
            
        if zeichensatz == 0:
            return 0
            
        entropie = len(self.passwort) * math.log2(zeichensatz)
        return round(entropie, 1)
    
    def bewerten(self):
        """Gibt Gesamtbewertung"""
        max_punkte = 12
        prozent = (self.bewertung["punkte"] / max_punkte) * 100
        entropie = self.berechne_entropie()
        
        if self.bewertung["punkte"] < 0:
            self.bewertung["staerke"] = " SEHR UNSICHER"
        elif prozent >= 80:
            self.bewertung["staerke"] = " SEHR STARK"
        elif prozent >= 60:
            self.bewertung["staerke"] = " STARK"
        elif prozent >= 40:
            self.bewertung["staerke"] = " MITTEL"
        else:
            self.bewertung["staerke"] = " SCHWACH"
            
        self.bewertung["prozent"] = round(prozent, 1)
        self.bewertung["entropie"] = entropie
        
    def bericht_speichern(self, dateiname="passwort_analyse.json"):
        """Speichert die Analyse als JSON"""
        bericht = {
            "zeitpunkt": datetime.now().isoformat(),
            "passwort_laenge": len(self.passwort),
            "bewertung": self.bewertung["staerke"],
            "punkte": self.bewertung["punkte"],
            "prozent": self.bewertung["prozent"],
            "entropie": self.bewertung["entropie"],
            "feedback": self.bewertung["feedback"],
            "tipps": self.bewertung["tipps"]
        }
        
        with open(dateiname, 'w', encoding='utf-8') as f:
            json.dump(bericht, f, indent=2, ensure_ascii=False)
        
        print(f"\n Bericht gespeichert: {dateiname}")

def main():
    print("\n" + "=" * 60)
    print(" PASSWORT-CHECKER - Sicherheitsanalyse für DTS")
    print("=" * 60)
    
    checker = PasswortChecker()
    
    # Test-Passwörter
    test_passwoerter = [
        "passwort123",
        "Admin123!",
        "MeinSicheresPasswort123!@#",
        "123456",
        "P@ssw0rt2026!Secure",
        "qwertz123"
    ]
    
    print("\n TESTE 6 VERSCHIEDENE PASSWÖRTER:")
    print("-" * 60)
    
    for pw in test_passwoerter:
        ergebnis = checker.analysieren(pw)
        
        print(f"\n GESAMTBEWERTUNG:")
        print(f"   Stärke: {ergebnis['staerke']}")
        print(f"   Punkte: {ergebnis['punkte']}/12 ({ergebnis['prozent']}%)")
        print(f"   Entropie: {ergebnis['entropie']} Bits")
        
        if ergebnis['tipps']:
            print(f"\n    TIPPS:")
            for tipp in ergebnis['tipps'][:2]:  # Max 2 Tipps anzeigen
                print(f"     • {tipp}")
        
        print("-" * 40)
    
    # Eigenes Passwort testen
    print("\n WILLST DU EIN EIGENES PASSWORT TESTEN?")
    eigenes = input("Passwort eingeben (oder Enter für Ende): ")
    
    if eigenes:
        ergebnis = checker.analysieren(eigenes)
        print(f"\n ERGEBNIS: {ergebnis['staerke']}")
        checker.bericht_speichern()

if __name__ == "__main__":
    main()