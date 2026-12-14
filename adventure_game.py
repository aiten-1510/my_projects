import time
import random


# this function makes time between every two strings
def print_pause(sent):
    print(sent)
    time.sleep(2)


# the user score
total_score = 0


# this function for the characters that the user will face
def character(role):
    villain = ["monster", "witch", "zombie"]
    good_creature = ["magical princess", "fairy", "angle"]
    if role == "bad":
        print(random.choice(villain))
    elif role == "good":
        print(random.choice(good_creature))


# this function shows the user how much his score after every step
def score_warning():
    global total_score
    if 0 < total_score <= 3:
        print(f"your current score is : {total_score}")
    elif total_score > 3:
        print(f"your current score is : {total_score}")
    elif total_score == 0:
        print(f"your current score is : {total_score}")
        print("sorry, you lose")
        end_or_play()


# this function is the situation which the user will face
# and from it the user chooses from two conditions that continue
# the story game
def field():
    global total_score
    print_pause(
        "You are now in the middle of the tulip field and"
        " you are walking forward and looking at your map."
    )
    print_pause("Suddenly you find yourself in front of two roads")
    print_pause(
        "one in the form of a slope and the other in the"
        " form of a bridge to another area."
    )
    time.sleep(2)
    x = input(
        "if you want to go through the slope road enter 1"
        " , if you want to go through the bridge road enter 2:"
    )
    expected_input = ["1", "2"]
    while x not in expected_input:
        print_pause("invalid input")
        x = input(
           "if you want to go through the slope road enter 1"
           " , if you want to go through the bridge road enter 2:"
        )
    if x == "1":
        cave()
    elif x == "2":
        castle()


# this function is one of the conditions that the user will choose from
# to continue the story game and reach the goal of the story
def cave():
    global total_score
    total_score = 0
    print_pause(
        "After you decided to follow the sloping path "
        "while going down the slope"
    )
    print_pause(
        " the light started to fade little by little and "
        "darkness became more and more prevalent."
    )
    print_pause(
        " In front of you is a stick and in your bag is a"
        " lighter."
        " Will you light it or will you walk in the dark?"
    )
    x = input(
        " To light the stick enter 1 and to walk in the dark" " enter 2:"
    )
    expected_input = ["1", "2"]
    while x not in expected_input:
        print_pause("invalid input")
        x = input(
            " To light the stick enter 1 and to walk in the dark" " enter 2:"
        )
    if x == "1":
        total_score += 1
        score_warning()
        print_pause("you increase 1 point because you are smart")
    elif x == "2":
        score_warning()
    print_pause(
        "After you light the stick, you discover that you are in a"
        " large cave. "
    )
    print_pause("You walk forward and there are two paths. ")
    print_pause(
        "The right one has a fire and the left one has a strange" " creature."
    )
    print_pause("what would you do ?")
    y = input("enter 1 for the right path , or enter 2 for the left path:")
    expected_input = ["1", "2"]
    while y not in expected_input:
        print_pause("invalid input")
        y = input("enter 1 for the right path , or enter 2 for the left path:")
    if y == "1":
        total_score += 1
        score_warning()
        print_pause("you increase 1 point because you are smart")
    elif y == "2":
        total_score = 0
        score_warning()
    print_pause("When you walked to the right path, you found")
    print(character("bad"))
    time.sleep(2)
    print_pause("what would you do ?")
    d = input(
        "enter 1 to run, enter 2 to fight it with your"
        " sword :"
    )
    expected_input = ["1", "2"]
    while d not in expected_input:
        print_pause("invalid input")
        d = input(
            "enter 1 to run, enter 2 to fight it with your"
            " sword :"
        )
    if d == "1":
        total_score -= 1
        score_warning()
        print_pause(
            "your score decreases 1 point, "
            "after you ran"
        )
    elif d == "2":
        total_score += 2
        score_warning()
        print_pause(
            "you are brave so your score increases 2 points,"
            " after you kill it"
        )
    print_pause("You walked forward and found three more complicated paths,")
    print_pause(" all of them dark and the light in your hand was small,")
    print_pause(
        " so you found something that suddenly appeared to you and" " it was"
    )
    print(character("good"))
    time.sleep(2)
    print_pause(
        "Do you think you should ask it to guide you or choose a random"
        " path?"
    )
    g = input("enter 1 to it for a help , or enter 2 to choose a random path:")
    expected_input = ["1", "2"]
    while g not in expected_input:
        print_pause("invalid input")
        g = input(
            "enter 1 to it for a help , or enter 2 to choose a random path:"
        )
    if g == "1":
        total_score += 1
        score_warning()
        print_pause("you increase 1 point because you are smart")
    elif g == "2":
        total_score = 0
        score_warning()
    print_pause(
        "it says to you to go through the middle path and gives you a "
        "magic light so you can pass"
    )
    print_pause("and you give it some sweets from your bag")
    print_pause(
        "then you keep walking until you reach the end of the path which"
        " was contains a big magic door"
    )
    print_pause("there was a lot of pieces of gold in the ground")
    print_pause(
        "in your opinion, you must give the gold to the door as a gift "
        "or throw the light in your hand on the door "
    )
    j = input(
        "enter 1 to give the door the gold , or enter 2 to throw the light "
        "in your hand:"
    )
    expected_input = ["1", "2"]
    while j not in expected_input:
        print_pause("invalid input")
        j = input(
            "enter 1 to give the door the gold "
            ", or enter 2 to throw the light in your hand:"
        )
    if j == "1":
        total_score += 1
        score_warning()
        print_pause("you increase 1 point because you are smart")
    elif j == "2":
        total_score == 0
        score_warning()
    print_pause(
        "after you give the door the gold it says to you welcome and opened"
        " and you walked out of the cave"
    )
    heaven()


# this function is one of the conditions that user will choose from
# to continue the story game and reach the goal of the story
def castle():
    global total_score
    total_score = 0
    print_pause("You made the decision to take the bridge path,")
    print_pause(
        " and while you were walking on the bridge, the fog began to spread"
    )
    print_pause(
        "so you did not care and continued your way towards the other side of"
        " the bridge."
    )
    print_pause(" At the end of the bridge, you found a large sign that said ")
    print_pause(" - Welcome to the castle of Wonders - ")
    print_pause(
        "and you saw strange and terrifying creatures, so you hid behind the "
        "trees,"
    )
    print_pause(
        " and you saw clothes similar to the clothes of these creatures."
    )
    print_pause("what would you do ?")
    w = input(
        "if you want to wear it enter 1 , if you want to ignore it enter 2:"
    )
    expected_input = ["1", "2"]
    while w not in expected_input:
        print_pause("invalid input")
        w = input(
            "if you want to wear it enter 1 "
            ", if you want to ignore it enter 2:"
        )
    if w == "1":
        total_score += 1
        score_warning()
        print_pause("you increase 1 point because you are smart")
    elif w == "2":
        total_score = 0
        score_warning()
    print_pause(
        "After you put on the clothes,"
        " according to your map you had to enter the palace,"
    )
    print_pause(
        " so you went towards the palace and entered and saw more strange and"
        " terrifying creatures"
    )
    print_pause(
        ", but you did not care and began to discover how you could reach "
        "heaven through this palace."
    )
    print_pause(
        "While you were exploring the place, you approached a corridor to"
        " explore it as well."
    )
    print_pause(
        " Suddenly, writing appeared on the wall next to you. Its content"
        " was:"
    )
    print_pause(
        " “What you are looking for is in this corridor. Continue on your "
        "way.”"
    )
    print_pause("you continue your way in this corridor until you found")
    print(character("bad"))
    time.sleep(2)
    print_pause(
        "He was able to discover your real identity. What will you do?"
    )
    m = input(
        "if you want to run enter 1 , if you want to fight it with your sword "
        "enter 2:"
    )
    expected_input = ["1", "2"]
    while m not in expected_input:
        print_pause("invalid input")
        m = input(
            "if you want to run enter 1 , "
            "if you want to fight it with your sword enter 2:"
        )
    if m == "1":
        total_score -= 1
        score_warning()
        print_pause(
            "your score decreases 1 point, "
            "after you ran from it"
        )
    elif m == "2":
        total_score += 2
        score_warning()
        print_pause(
            "you are brave so your score increases 2 points,"
            " after you kill it"
        )
    print_pause(
        "you continue walking in the corridor until"
        " you reach it end and suddenly!!"
    )
    print_pause(
        "you found writing appeared on the wall in front of you again."
        " Its content was:"
    )
    print_pause("- keep going and enter the room beside you -")
    print_pause("and a door appeared beside you so you entered it")
    print_pause(
        "you found in it another door closed with several locks and in"
        " the ground in the corner of the room a"
    )
    print(character("good"))
    time.sleep(2)
    print_pause(
        "and it was tied to the wall beside it told you he knows how to"
        " open this door "
        "but firstly help him and remove these ties "
    )
    k = input(
        "what will you do ? to help her enter 1,"
        " or use your hammer in damaging enter 2 the door:"
    )
    expected_input = ["1", "2"]
    while k not in expected_input:
        print_pause("invalid input")
        k = input(
           "what will you do ? to help her enter 1,"
           " or use your hammer in damaging enter 2 the door:"
        )
    if k == "1":
        total_score += 2
        score_warning()
        print_pause("you increase 2 point because you are smart")
    elif k == "2":
        print_pause(
            " by hitting the door with the hammer the door gets "
            "stronger because it is a magic door"
        )
        total_score = 0
        score_warning()
    print_pause(
        "after you help her , start saying strange spells on"
        " the door then the door is opened "
    )
    print_pause(
        "so you give her some sweets from your bag as a " "strange spells"
    )
    print_pause(
        " then you entered the other room so you found in"
        " it a big magic mirror asking you for the keyword"
    )
    print_pause(
        "In the middle of the right wall, you found a small"
        " table with a small folded paper on it."
    )
    n = input(
        "if you want to take the paper enter 1 , if you want"
        " to damage the mirror with your hammer enter 2:"
    )
    expected_input = ["1", "2"]
    while n not in expected_input:
        print_pause("invalid input")
        n = input(
            "if you want to take the paper enter 1 , if you want"
            " to damage the mirror with your hammer enter 2:"
        )
    if n == "1":
        total_score += 2
        score_warning()
        print_pause("you increase 2 point because you are smart")
    elif n == "2":
        total_score = 0
        score_warning()
    print_pause(
        " you grabbed the paper and opened it you found a word in"
        " it so you say it to the mirror "
    )
    print_pause(
        " then the paper disappeared and a strong white light "
        "that you cant see from it fill the room"
    )
    heaven()


def heaven():
    # this the goal of the story game which the user have to reach
    global total_score
    print_pause(
        "suddenly you find yourself in a big wide green area "
        "contains al what you want"
    )
    print_pause(" wait a minute it the heaven!!!!")
    print_pause("yappyyy!! you did it congratulations !!!!!")
    print(f"your current score is : {total_score}")
    print_pause("_game is over_")


def main_function():
    # this is the main function which explains for the user what is happening
    print_pause(
        "You are now in your home. In your hand is a map to" " go to heaven."
    )
    print_pause(
        " On your back is a bag. In it are a sword,"
        " a hammer, a lighter, and some sweets"
    )
    print_pause(
        "Then you left your house heading to a field" " according to your map."
    )
    print_pause(
        "You arrived at the field and found that it"
        " was a very large field of tulips, but it was a bit strange"
    )
    field()


def play_again():
    # this function after ending the game ask the user
    # if he wants to continue or not
    while True:
        main_function()
        ask = input(
            "Do you want to play again ?:" "(enter 1 for yes or 2 for no)"
        )
        expected_input = ["1", "2"]
        while ask not in expected_input:
            print_pause("invalid input")
            ask = input(
                "Do you want to play again ?:" "(enter 1 for yes or 2 for no)"
            )
        if ask == "1":
            main_function()
        elif ask == "2":
            print("thanks for playing my game")
            break


def end_or_play():
    # this function if the user lose it asks the user
    # if he wants to continue or not
    while True:
        ask = input(
            "Do you want to play again ?:" "(enter 1 for yes or 2 for no)"
        )
        expected_input = ["1", "2"]
        while ask not in expected_input:
            print_pause("invalid input")
        if ask == "1":
            main_function()
        elif ask == "2":
            print("thanks for playing my game")
            break


if __name__ == "__main__":
    play_again()
