from tkinter import *
import math
from pygame import mixer
import speech_recognition as sr

# ---------------- AUDIO INIT ----------------
mixer.init()

# ---------------- MAIN WINDOW ----------------
root = Tk()
root.title("Scientific Calculator with Voice Input")
root.state("zoomed")
root.config(bg="#462c50")

# ---------------- CENTER FRAME ----------------
main_frame = Frame(root, bg="#f1f0ec", bd=10, relief=RIDGE)
main_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

# ---------------- HEADING ----------------
Label(
    main_frame,
    text="Scientific Calculator with Voice Input",
    font=("arial", 20, "bold"),
    bg="#ececf1",
    fg="#2c3e50",
    pady=10
).grid(row=0, column=0, columnspan=8)

# ---------------- ENTRY FIELD ----------------
entryField = Entry(
    main_frame,
    font=("arial", 24, "bold"),
    bg="slate gray",
    fg="white",
    bd=10,
    relief=SUNKEN,
    width=30,
    justify=RIGHT
)
entryField.grid(row=1, column=0, columnspan=8, padx=10, pady=10)

# ---------------- CLICK FUNCTION ----------------
def click(value):
    try:
        if value == "C":
            entryField.delete(0, END)

        elif value == "=":
            result = eval(entryField.get())
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "√":
            result = math.sqrt(float(entryField.get()))
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "sin":
            result = math.sin(math.radians(float(entryField.get())))
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "cos":
            result = math.cos(math.radians(float(entryField.get())))
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "tan":
            result = math.tan(math.radians(float(entryField.get())))
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "log":
            result = math.log10(float(entryField.get()))
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "ln":
            result = math.log(float(entryField.get()))
            entryField.delete(0, END)
            entryField.insert(0, result)

        elif value == "π":
            entryField.insert(END, math.pi)

        elif value == "e":
            entryField.insert(END, math.e)

        else:
            entryField.insert(END, value)

    except:
        entryField.delete(0, END)
        entryField.insert(0, "Error")

# ---------------- VOICE INPUT ----------------
def audio():
    try:
        mixer.music.load("music1.mp3")
        mixer.music.play()

        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            voice = recognizer.listen(source)

        text = recognizer.recognize_google(voice).lower()

        replacements = {
            "plus": "+",
            "minus": "-",
            "into": "*",
            "multiply": "*",
            "multiplied by": "*",
            "divide": "/",
            "divided by": "/"
        }

        for word, symbol in replacements.items():
            text = text.replace(word, symbol)

        mixer.music.load("music2.mp3")
        mixer.music.play()

        result = eval(text)
        entryField.delete(0, END)
        entryField.insert(0, result)

    except:
        entryField.delete(0, END)
        entryField.insert(0, "Voice Error")

# ---------------- BUTTONS ----------------
buttons = [
    'C', '(', ')', '/', '√', 'sin', 'cos', 'tan',
    '7', '8', '9', '*', 'log', 'ln', 'π', 'e',
    '4', '5', '6', '-', '**', '', '', '',
    '1', '2', '3', '+', '', '', '', '',
    '0', '.', '=', '', '', '', '', ''
]

row = 2
col = 0

for btn in buttons:
    if btn != "":
        Button(
            main_frame,
            text=btn,
            width=5,
            height=2,
            font=("arial", 16, "bold"),
            bg="#34495e",
            fg="white",
            relief=SUNKEN,
            activebackground="#1abc9c",
            command=lambda x=btn: click(x)
        ).grid(row=row, column=col, padx=3, pady=3)

    col += 1
    if col > 7:
        col = 0
        row += 1

# ---------------- MIC BUTTON ----------------
Button(
    main_frame,
    text="🎤",
    font=("arial", 18),
    bg="#e74c3c",
    fg="white",
    width=5,
    command=audio
).grid(row=2, column=7)

root.mainloop()
