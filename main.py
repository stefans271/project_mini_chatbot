#Bot primi tekst od korisnika
#traži ključne reči
#daje odgovor ili kaže da ne razume
#prekida komunikaciju i zatvara chat

import tkinter as tk  #uvozimo biblioteku za korisnicki interfejs
import datetime  #uvozimo biblioteku za datum i vreme
import platform  #uvozimo biblioteku za OS
import psutil   #instaliramo i uvozimo biblioteku za RAM, CPU

# Funkcija koja vraca odgovor minichatbota:
def chatbot(user_input):
    user_input = user_input.lower() #user_input ce biti sa malim slovima

    if user_input in ["izlaz", "zbogom"]:
        return "dovidjenja",True
        #chatbot() vrati 2 vrednosti: # vrednost end_chat => True - zatvori s prozor
        # response=>"dovidjenja"

    elif "zdravo" in user_input or "cao" in user_input:
        return "Zdravo! Kako mogu da pomognem?", False
    #chatbot() vrati 2 vrednosti: response => "Zdravo! Kako mogu da pomognem?"
    # i vraca vrednost end_chat => False
    elif "kako si" in user_input:
        return "Dobro sam, hvala na pitanju, kako ste vi?! 😊", False
    elif "ime" in user_input:
        return "Ja sam jednostavan minichatbot.", False
    elif "vreme" in user_input or "sat" in user_input:
        trenutno = datetime.datetime.now().strftime("%H:%M")
        return f"Trenutno vreme je {trenutno}", False
    elif "datum" in user_input:
        datum = datetime.datetime.now().strftime("%d.%m.%Y")
        return f"Danasnji datum je {datum}", False
    elif ("konfiguracija" in user_input or "racunar" in user_input or
          "specifikacije" in user_input):
        system = platform.system()
        node = platform.node()
        processor = platform.processor()
        ram = round(psutil.virtual_memory().total / (1024 ** 3), 2)
        cpu = psutil.cpu_percent(interval=1)
        odgovor = (
            "Evo informacija o tvom računaru:\n"
            f"- Operativni sistem: {system}\n"
            f"- Naziv računara: {node}\n"
            f"- Procesor: {processor}\n"
            f"- RAM: {ram} GB\n"
            f"- Trenutno opterećenje CPU: {cpu}%" )
        return odgovor, False
    elif "hvala" in user_input:
        return "Nema na cemu! 😊", False
    elif "pomoc" in user_input:
        return "Možeš me pitati za vreme, datum, specifikacije racunara...", False
    elif "ko te je napravio" in user_input:
        return "Napravio me je Stefan Savic, jedan polaznik Python kursa 😄", False
    elif "ko je najlepsi" in user_input or "koja je najlepsa" in user_input:
        return "Najlepsa je Jelena Savic 😊",False
    elif "koliko imas godina" in user_input:
        return "Nemam godine, ja sam program!", False
    else:
        return ("Nisam vas razumeo? \n"
                "Hteli ste da me pitate za vreme/datum, "
                "kako sam, kako se zovem, koliko imam godina,\n"
                "ko me je napravio, konfiguracija racunara?"), False

def send_message():  #funkcija za ispis odgovora chatbot() na upite, i kontrolu prozora
    user_input = user_entry.get()  #promenljiva dobija vrednost koja je uneta u user_entry
    if user_input.strip() != "": #ukoliko upit nije prazan...ima nekih reci
        chat_text.config(state='normal')  #textbox je slobodan za ispisivanje
        chat_text.insert(tk.END, "Ti: " + user_input + "\n") #od kraja textboxa se unosi upit
        response, end_chat = chatbot(user_input) #user_input vraca 2 vrednosti
        chat_text.insert(tk.END, "Bot: " + response + "\n\n")  #ispisi odgovor iz chatbot() u
                                                               # textbox,sa praznim narednim redom
        #user_input vraca False i odgovor bota ispisuje se u textbox
        chat_text.config(state='disabled')  #textbox je zakljucan za ispisivanje
        chat_text.see(tk.END)  # automatski scroll do kraja
        user_entry.delete(0, tk.END)  #obrisi sve uneto iz polja user_entry
        if end_chat:  #ako user_input vrati True, chatbot ne daje odgovor u textbox
            window.destroy()  #zatvori prozor

# Kreiranje GUI prozora
window = tk.Tk()
window.title("Mini ChatBot")  #naslov prozora
window.geometry("500x250") #Width x Height dimensions

# FRAME za prikaz chat-a
chat_frame = tk.Frame(window) #kreiraj Frame (okvir)
chat_frame.pack(pady=5,padx=5,fill="both", expand=True) #rasiri po celom window

# Text za chat i scrollbar
chat_text = tk.Text(chat_frame, height=5 , bg="white",  #textbox ima visinu 5px
            fg="black",font=("Arial", 11), state='disabled') #nema pisanja u textbox
chat_text.pack(side="left", fill="both", expand=True) #napravi textbox sleva po celoj duzini
scrollbar = tk.Scrollbar(chat_frame, command=chat_text.yview) #vezujemo scroll za text
scrollbar.pack(side="right", fill="y") #pravimo scroll
chat_text.config(yscrollcommand=scrollbar.set) #update scroll u odnosu na textbox

# FRAME za upite
input_frame = tk.Frame(window)
input_frame.pack(fill="x")  #frame za user entry i send_button - po celoj duzini X-pravca

# Label za unos teksta:
tk.Label(input_frame,text="Postavite pitanje:",font=("Arial", 12),
bg="black",fg="white").pack(side="left", padx=5)
#crno-bela labela za oznacavanje pored unosa user_entry

# Polje za unos korisnika
user_entry = tk.Entry(input_frame,font=("Arial", 12),bg="yellow")  #zuta pozadina za upit prema botu
user_entry.pack(side="left", fill="x", expand=True, padx=5) ##rasiri po celom slobodnom X-pravcu

# Dugme za slanje upita
send_button = tk.Button(input_frame, text="Pošalji", command=send_message, font=("Arial", 12))
send_button.pack(padx=5,side="right")  #desna strana windowa, pored user_entry

# Enter taster ->  šalje upit, isto kao i funkcija dugmeta
window.bind('<Return>', lambda event: send_message())  #kad se stisne Enter, pozovi send_message

window.mainloop()