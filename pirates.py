codebook = {1: "Sailing",
            2: "the seven seas",
            3: "and",
            4: "Through",
            5: "sails",
            6: "rides",
            7: "Our sturdy ship",
            8: "crashing waves",
            9: "strong and brave",
            10: "stormy skies",
            11: "bold and wise",
            12: "Heave ho!",
            13: "We are sailing",
            14: "rolling seas",
            15: "salty spray",
            16: "night and day",
            17: [12, 12],
            18: [13, 2],
            19: [17, 18],
            20: [19, 19]
            }

sea_shanty = [[1, 2],
              [4, 10, 3, 8],
              [7, 6, 9],
              [4, 8, 3, 10],
              [7, 5, 11],
              [20],
              [4, 14, 3, 15],
              [7, 6, 16],
              [4, 15, 3, 14],
              [7, 5, 2],
              [20]]


n = len(sea_shanty)

for i in range(0, len(sea_shanty)):
    for j in range(0, len(sea_shanty[i])):

        numbers = [sea_shanty[i][j]]

        while True:
            new_numbers = []

            for number in numbers:

                value = codebook[number]

                if type(value) == list:
                    for item in value:
                        new_numbers.append(item)
                else:
                    new_numbers.append(value)

            numbers = new_numbers

            if type(numbers[0]) == str:
                break

        for word in numbers:
            print(word, end=" ")

    print()
