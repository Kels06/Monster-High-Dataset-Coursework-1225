import csv
with open('monsterhigh.csv') as csv_file:
    csv_read=csv.reader(csv_file, delimiter=',')

class Character: #classes were used to make the organised instead of using lists
    def __init__(self, name, group ):
        self.name = name #made possible to have custom data types, having data about each character stored in one object
        self.group = group
        self.score = 0

    def add_score(self, amount):
        self.score += amount

def load_characters(filename):
    characters = load_characters("monsterhigh.csv")# finding the best ways to load the characts from the csv file was created with AI
    characters = []
    group_map = {
        "Frankie Stein": 1, "Operetta": 1, #are the characters used in the quiz, with assigned group numbers
        "Draculaura": 2, "Kiyomi Haunterly": 2,
        "Lagoona Blue": 3, "Finnegan Wake": 3,
        "Clawdeen": 4, "Cleo de Nile": 4,
        "Amanita Nightshade": 5, "Venus McFlytrap": 5 
    }

    with open(monsterhigh.csv, encoding= "utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = row["Name"] #follows the column name in the csv file
            if name in group_map:
                group_number = group_map[name]
                characters.append(character(name, group_number))
    return characters

#quiz questions
def ask_questions(characters):
    def award(group):
        for c in characters:
            if c.group == group:
                c.add_score(1) #when the user picks answer, the corresponding group recieves a point
    print("Welcome to the Monster High Character Quiz! When selecting your answer please type the corresponding letter\n")

    #--------------question 1-------------------
    q1 = input("1) Out of these answers, what is your preferred setting?/n"
               "a) Tropical Beach\nb) Dark mysterious castle\nc) Bustling shopping mall/n"
               "d) A beautiful forest\ne) A busy theme park\n> ").lower()
    if q1 == "a": award (3)
    elif q1 == "b": award(2)
    elif q1 == "c": award(4)
    elif q1 == "d": award (5)
    elif q1 =="e": award (1)

    #------------question 2---------------------
    q2 = input("\n2) Ideal trip?\n"
               "a) Relaxing beach resort\nb) City break exploring\nc) Hiking/camping\n"
               "d) A music festival\ne) Spa retreat\n> ").lower()
    if q2 == "a": award(3)
    elif q2 == "b": award(4)
    elif q2 == "c": award(5)
    elif q2 == "d": award(1)
    elif q2 == "e": award(2)

    #------------question 3--------------------
    q3= input("\n3) What do you like to do in your free time?/n"
              "a) Arts and creative projects\nb) Relax at home\nc) Go out with friends\n"
              "d) Out of walks in nature\ne) Trya new sport\n> ").lower()
    if q3 == "a": award(1)
    elif q3 == "b": award(2)
    elif q3 == "c": award(4)
    elif q3 == "d": award(5)
    elif q3 == "e": award(3)

    #-------------question 4------------------
    q4 = input("\n4) What's your ideal living environment?\n"
               "a) A busy city apartment\nb) Suburban House\nc Rural cosy cabin\n"
               "d) Coastal House\ne) Shared dorm with your friends\n> ").lower()
    if q4 == "a": award (4)
    elif q4 == "b": award (5)
    elif q4 == "c": award (2)
    elif q4 == "d": award (5)
    elif q4 == "e": award (1)

    #--------------question 5----------------
    q5 = input("\n5) Preferred colour tones?\n"
               "a) Bright\nb) Bold\nc) Cool tones\nd) Warm tones\ne) Monochrome\n> ").lower()
    if q5 == "a": award (5)
    elif q5 == "b": award (4)
    elif q5 == "c": award (3)
    elif q5 == "d": award (2)
    elif q5 == "e": award (1)

    #-------------question 6-----------------
    q6 = input("\n6) What's your favourite movie genre?\n"
                  "a) Comedy\nb) Action\nc) Romance\nd) Fantasy\ne) Drama\n> ").lower()
    if q6 == "a": award(1)
    elif q6 == "b": award (3)
    elif q6 == "c": award(2)
    elif q6 == "d": award(5)
    elif q6 == "e": award (4)

    #-----------question 7-------------------
    q7 = input("\n7) What's your ideal aesthetic?\n"
               "a) Trendy/fashionable\nb) Practical/Comfortable\nc) Classic/Timeless\n"
               "d) Vintage/Unique\ne) Thrifted/Upcycled\n> ").lower()
    if q7 == "a": award (4)
    elif q7 == "b": award (3)
    elif q7 == "c": award (1)
    elif q7 == "d": award (2)
    elif q7 == "e": award (5)

    #------------question 8-----------------
    q8 = input("\n8) Whats your preferred type of entertainment?\n"
               "a) Streaming\nb) Reading\nc) Podcasts\nd) Live Events\ne) Journaling\n> ").lower()
    if q8 == "a": award(4)
    elif q8 == "b": award(5)
    elif q8 == "c": award(3)
    elif q8 == "d": award(1)
    elif q8 == "e": award(2)

    #------------question 9----------------
    q9 = input("\n9) What's your favourite food type?\n"
               "a) International\nb) Home-cooked\nc) Fine dining\nd Fast food\ne) Fresh Salad\n> ").lower()
    if q9 == "a": award(2)
    elif q9 == "b": award (5)
    elif q9 == "c": award (4)
    elif q9 == "d": award (1)
    elif q9 == "e": award (3)

    #-----------question 10---------------
    q10 = input("\n10) Favourite Flavour?\n"
                "a) Sweet\nb) Spicy\nc) Sour\nd) Salty\ne) Umami\n> ").lower()
    if q10 == "a": award (2)
    elif q10 == "b": award (4)
    elif q10 == "c": award (5)
    elif q10 == "d": award (3)
    elif q10 == "e": award (1)

    return characters

def best_match(characters):
    group_scores = {1:0, 2:0, 3:0, 4:0, 5:0} #finds the highest scoring group

    for c in characters:
        group_scores[c.group] += c.score
    best_group = max(group_scores, key=group_scores.get)

    candidates = [c for c in characters if c.group == best_group] #algorithm for finding the character inside that group with the highest score
    candidates.sort(key=lambda x: x.score, reverse=True)#notme

    return candidates[0] #finding the top scoring character

def main():
    characters = load_characters("monsterhigh.csv")
    characters = ask_questions(characters)
    best = best_match(characters)

    print("\n Your perfect Monster High Match is...")#displays the characters belonging to the winning group
    print(f"{best.name} (Group {best.group})")
    print (f"Personality Score: {best.score}")

if __name__ == "__main__":
    characters = load_characters("monsterhigh.csv")
    run_quiz(characters)


