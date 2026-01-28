import random
print("**WELCOME TO HANGMAN GAME**")
chance=6
print("you have",chance,"attempts")
fruit=["orange","banana","apple","mango"]
furniture=["table","chair","desk","bed"]
colors=["red","green","black","yellow"]
flowers=["rose","lotus","sunflower","lily","jasmine"]
countries=["india","japan","usa","germany","france"]
animals=["lion","tiger","elephant","dog","cat"]
combined=fruit+furniture+colors+flowers+countries+animals
word=random.choice(combined)
if word in fruit:
    print("Guess a fruit name")
elif word in furniture:
    print("Guess a furniure name")
elif word in colors:
    print("Guess a color name")
elif word in flowers:
    print("Guess a flower name")
elif word in animals:
    print("Guess a animal name")
else:
    print("Guess a country name")
guessed_letters=[]

while chance>0:
    display_word = ""
    
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord:", display_word)

    if "_" not in display_word:
        print("🎉 You win! The word was:", word)
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct guess 👍")
    else:
        guessed_letters.append(guess)
        chance -= 1
        print("Wrong guess ❌ Tries left:", chance)

if chance == 0:
    print("💀 Game Over! The word is",word)
