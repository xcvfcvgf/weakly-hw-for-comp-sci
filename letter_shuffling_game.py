print("welcome to the guess the number challenge. You will be given 26 letters in a chaotic order and you wil have to guess which letter is at the same position as it would be in the alphabet"
        "hope you are excited to start!"
      "you will have 10 round during this game"
      "For each sorrect answer you will get 1 point"
      "if you will guess 1 of the round incorrectly then the game is over")

alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J",
            "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T",
            "U", "V", "W", "X", "Y", "Z"]


points = 0
incorrect = 0
round = 0

while incorrect < 1 and round < 10:
        import random
        
        correct_letter_position = random.randint(0, len(alphabet) - 1)
        
        def shuffling():
            alphabet_for_shuffling = []
            for i in range(0, len(alphabet.copy())-1):
                if i != correct_letter_position:
                    alphabet_for_shuffling.append(alphabet[i])
            random.shuffle(alphabet_for_shuffling)
            while alphabet_for_shuffling[correct_letter_position] == alphabet[correct_letter_position]:
                random.shuffle(alphabet_for_shuffling)
            alphabet_for_shuffling.insert(correct_letter_position, alphabet[correct_letter_position])
            return alphabet_for_shuffling       
        shuffling()
        alphabet_for_shuffling = shuffling()
        
        print("Your letter combination is:"
              + str(alphabet_for_shuffling))
        
        answer = str(input("now you can guess your letter"))
        
        if answer.title == alphabet[correct_letter_position]:
            print("you guessed the letter correctly")
            points += 1
            round += 1
            print("moving to the round number " + int(round +1) +
            "you have:" + points + "points")
        else:
            print("you didn't guess the letter correctly"
                    + "the correct letter was" + alphabet[correct_letter_position]
                  + "Game Over")
            incorrect += 1

print("You have" + str(points) + " points"
      + "hope you enjoyed the game!")
