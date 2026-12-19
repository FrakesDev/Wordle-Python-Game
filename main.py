import pygame
import time
import random


def check(word, secret):
    word = word.lower()
    secret = secret.lower()

    word_status = {
    0:"Red",
    1:"Red",
    2:"Red",
    3:"Red", 
    4:"Red",
    }

    used_secret = [False] * len(secret)

    for i in range(len(word)):
        if word[i] == secret[i]:
            word_status[i] = "Green"
            used_secret[i] = True


    for i in range(len(word)):
        if word_status[i] == "Green":
            continue

        for s in range(len(secret)):
            if word[i] == secret[s] and not used_secret[s]:
                word_status[i] = "Yellow"
                used_secret[s] = True
                break

    return word_status
                
class InputBox:

    def __init__(self, left, down):
        self.left = left
        self.down = down
        self.position = (left, down)

        self.rect = pygame.Rect((self.position), (100,100))
        self.colour = (192,192,192)
        self.letter = ""
        self.used = False

        self.font = pygame.font.Font(None, 100)

def drawBoxes(window, boxgrid):
    
    for n in range(len(boxgrid)):
        for box in boxgrid[n]: 
            pygame.draw.rect(window, box.colour, box.rect, border_radius=20)

            text = box.font.render(box.letter, True, (255, 255, 255))
            window.blit(text, text.get_rect(center=box.rect.center))

def drawTitle(window, big, small):
    title_font = pygame.font.Font( None, 200)
    title_text = title_font.render(big, True, (255,255,255))

    sub_font = pygame.font.Font(None, 50)
    sub_text = sub_font.render(small, True, (255,255,255))

    window.blit(title_text, (50, 25))
    window.blit(sub_text, (125, 150))

def Reveal():
    for box in boxgrid[row]:
        colour = word_status[boxgrid[row].index(box)] 

        if colour == "Green":
            box.colour = (0,255,0)

        elif colour == "Yellow":
            box.colour = (204,204,0)

        else:
            box.colour = (255,0,0)

        pygame.draw.rect(window, box.colour, box.rect, border_radius=20)

def checkComplete():

    global big, small, game_over
    
    if word_status == complete:
        del boxgrid[row+1:]
        drawBoxes(window, boxgrid)

        big = f"{row + 1} Guesses"
        small = f"PRESS 1 TO PLAY AGAIN"
        game_over = True

        drawTitle(window, big, small)                

def makeSecret():


    with open("words.txt", "r") as file:
        lines = file.readlines()
        word_num = random.randint(1, 2014)
        current_line = 1

        for line in lines:
            current_line +=1

            if current_line == word_num:
                secret = line
                return secret.strip() 

def Restart():
    global big, small, boxgrid, row, game_over, secret, guess, letters_entered

    
    game_over = False
    row = 0

    boxgrid = [[InputBox(50, 200), InputBox(180, 200), InputBox(310, 200), InputBox(440, 200), InputBox(570, 200)],
           [InputBox(50, 340), InputBox(180, 340), InputBox(310, 340), InputBox(440, 340), InputBox(570, 340)],
           [InputBox(50, 480), InputBox(180, 480), InputBox(310, 480), InputBox(440, 480), InputBox(570, 480)],
           [InputBox(50, 620), InputBox(180, 620), InputBox(310, 620), InputBox(440, 620), InputBox(570, 620)],
           [InputBox(50, 760), InputBox(180, 760), InputBox(310, 760), InputBox(440, 760), InputBox(570, 760)],
           [InputBox(50, 900), InputBox(180, 900), InputBox(310, 900), InputBox(440, 900), InputBox(570, 900)],]
    drawBoxes(window, boxgrid)

    big, small = "WORDLE", "Guess the word in 6 guesses"
    drawTitle(window, big, small)

    secret = makeSecret()
    guess = ""
    letters_entered = 0



pygame.init() #initialises pygame

# DISPLAY
clock = pygame.time.Clock() 
width = 750
height = 1100
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("WORDLE")

big = "WORDLE"
small = "Guess the word in 6 guesses"


boxgrid = [[InputBox(50, 200), InputBox(180, 200), InputBox(310, 200), InputBox(440, 200), InputBox(570, 200)],
           [InputBox(50, 340), InputBox(180, 340), InputBox(310, 340), InputBox(440, 340), InputBox(570, 340)],
           [InputBox(50, 480), InputBox(180, 480), InputBox(310, 480), InputBox(440, 480), InputBox(570, 480)],
           [InputBox(50, 620), InputBox(180, 620), InputBox(310, 620), InputBox(440, 620), InputBox(570, 620)],
           [InputBox(50, 760), InputBox(180, 760), InputBox(310, 760), InputBox(440, 760), InputBox(570, 760)],
           [InputBox(50, 900), InputBox(180, 900), InputBox(310, 900), InputBox(440, 900), InputBox(570, 900)],]


guess = ""
secret = makeSecret()
letters_entered = 0
row = 0
tries = 0
complete = {0: 'Green', 1: 'Green', 2: 'Green', 3: 'Green', 4: 'Green'}
game_over = False


run = True
while run:
    
    window.fill((47,79,79)) #colours bg
    drawTitle(window, big, small)
    drawBoxes(window, boxgrid)


    for event in pygame.event.get(): # main loop

        if event.type == pygame.QUIT:
            run = False
        

        #start of enter

        if event.type == pygame.KEYDOWN: #checks key pressed

            entered = event.unicode #entered letter
            found = False

            if game_over == True:
                found = True
                if event.key == pygame.K_1:
                    Restart()
                continue

            if entered.isalpha() == False: # checks if it is a letter
                found = True
            
            
            
            for box in boxgrid[row]:
                if box.used == False and found == False:
                    current_box = box
                    found = True
                    break
            

            try:
 
                if letters_entered == 5:
                    if event.key == pygame.K_RETURN:
                        word_status = check(guess, secret)
                        Reveal()
                        checkComplete()

                        row = row+1
                        letters_entered = 0
                        guess = ""

                        if row == 6 and not game_over:
                            big, small = secret, "PRESS 1 TO RESTART"
                            drawTitle(window,big,small)
                            game_over = True
                        


                

                else:
                    #DRAWS LETTER IF NOT LAST
                    current_box.letter = entered
                    drawBoxes(window, boxgrid)
                    current_box.used = True

                    guess = guess + entered
                    letters_entered = letters_entered + 1
            
            except:# just incase letter is not a letter
                pass


    pygame.display.flip()
    clock.tick(60)


pygame.quit()