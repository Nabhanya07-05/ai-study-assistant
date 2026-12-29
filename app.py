print("AI Study Assistant")

notes = {
    "api": "An API lets two software programs communicate.",
    "python": "Python is a programming language used to build many kinds of software."
}

topic = input("Ask about API or Python: ").lower()

if topic in notes:
    print(notes[topic])
else:
    print("I don't have a note about that topic yet.")
