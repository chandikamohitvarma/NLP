def dialog_act(sentence):

    sentence = sentence.lower()

    if sentence.endswith("?"):
        return "Question"

    elif "thank" in sentence:
        return "Thanking"

    elif "hello" in sentence or "hi" in sentence:
        return "Greeting"

    elif "bye" in sentence:
        return "Goodbye"

    else:
        return "Statement"


dialogs = [
    "Hello",
    "How are you?",
    "Thank you",
    "I am fine.",
    "Bye"
]

for d in dialogs:
    print(d, "->", dialog_act(d))
