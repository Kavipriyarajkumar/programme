def reverse_string(text):
    return text[::-1]
def count_words(text):
    words=text.split()
    return len(words)
print("Flow controls,Functions and String manipulation:")
input_text=input("Enter a sentence:")
if input_text.startswith("Dharun is a good boy"):
    print("Greeting:dharun is a good boy!")
elif input_text.startswith("Good Bye"):
    print("parting:Goodbye")
else: 
    print("custom text:input_text")
reverse_text=reverse_string(input_text)
print("reverse word:",reverse_text)
count_text=count_words(input_text)
print("Word_count:",count_text)

OUTPUT:
    Flow controls,Functions and String manipulation:
    Enter a sentence:Dharun is a good boy
    Greeting:dharun is a good boy!
    reverse word: yob doog a si nurahD
    Word_count: 5
