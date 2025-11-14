
import turtle as trtl
import random
import time

# ------------- constants and globals -------------
APPLE_IMAGE = "apple.gif"          
BACKGROUND_IMAGE = "background.gif" 

letter_list = list("asdfjkl")
current_letter = ""   

timer = 45
counter_interval = 1000
timer_up = False

apple = trtl.Turtle()  
letter = trtl.Turtle()
score = trtl.Turtle()
points = 0
           
counter = trtl.Turtle()
counter.hideturtle()
counter.penup()
counter.goto(150,150)

# set up the screen
wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.bgpic(BACKGROUND_IMAGE)
wn.addshape(APPLE_IMAGE)

apple.penup()
apple.hideturtle()
letter.hideturtle()
score.hideturtle()
score.penup()

# ------------- functions students will complete -------------

def countdown():
  global timer, timer_up
  counter.clear()
  if timer <= 0:
    counter.write("Time's Up", font=("Arial", 20, "normal"))
    timer_up = True
  else:
    counter.write("Timer: " + str(timer), font=("Arial", 20, "normal"))
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval) 

def animate_drop():
    global current_letter
    global points
    
    xcoord = apple.xcor()
    ycoord = apple.ycor()
    
    # Check if the apple has reached the bottom
    if ycoord > -150:
        # Move one step down
        ycoord = ycoord - 70 # Adjust this value for speed
        
        # Redraw apple and letter at the new position
        letter.clear()
        apple.goto(xcoord, ycoord)
        letter.goto(xcoord - 10, ycoord - 35)
        letter.write(current_letter, font=("Arial", 40, "bold"))
        
        # Schedule the next step of the drop
        wn.ontimer(animate_drop, 300) # Use 300ms delay instead of time.sleep(.3)
        
    else:
        # End of the drop animation
        apple.hideturtle()
        letter.clear()
        points += 1              # Increment score
        update_score()           # Update the score display
        draw_apple_and_letter()  # Draw the next apple and letter
      

def generate_random_letter():
    if len(letter_list) == 0:
        return ""
    else:
        number_of_letters = len(letter_list)
        slot = random.randint(0, number_of_letters - 1)
        current_letter = letter_list.pop(slot)
        return current_letter

def get_random_xy():
    x = random.randint(-300, 300)
    y = random.randint(50, 250)
    return (x, y)


def draw_apple_and_letter():
    global points
    global current_letter
    global location

    apple.clear()          # erase old letter
    apple.shape(APPLE_IMAGE)

    letter.hideturtle()
    update_score()

    current_letter = generate_random_letter()
    if current_letter == "":
        apple.hideturtle()
        return
    location = get_random_xy()
    apple.hideturtle()
    apple.goto(location[0], location[1])
    
    letter.penup()
    letter.goto([location[0] - 10, location[1] - 35])
    letter.write(current_letter, font = ("Arial", 40, "bold")), apple.showturtle()
    
    

def drop_apple():
    global letter
    global ycoord
    xcoord = apple.xcor()
    ycoord = apple.ycor()
    
    while ycoord > -150:
        letter.clear()
        apple.hideturtle()
        apple.goto(xcoord, ycoord)
        apple.showturtle()
        letter.goto(xcoord - 10, ycoord - 35)
        letter.write(current_letter, font = ("Arial", 40, "bold"))
        apple.showturtle()
        ycoord = ycoord - 70
        time.sleep(.3)
    else: 
        apple.hideturtle(), letter.clear()

def update_score():
    score.clear()
    score.goto(-250, 150)
    score.write(f"Score: {points}", font=("Arial", 20, "normal")) # Set a font for visibility







# ------------- key handling -------------

def handle_key(letter_pressed):
    global current_letter
    if letter_pressed == current_letter:
        animate_drop()

# individual key functions 
def press_a():
    handle_key("a")

def press_s():
    handle_key("s")

def press_d():
    handle_key("d")

def press_f():
    handle_key("f")

def press_j():
    handle_key("j")

def press_k():
    handle_key("k")

def press_l():
    handle_key("l")




# ------------- basic setup and start -------------

# draw the first apple and letter
draw_apple_and_letter()
print(generate_random_letter())

# connect keys
wn.onkeypress(press_a, "a")
wn.onkeypress(press_s, "s")
wn.onkeypress(press_d, "d")
wn.onkeypress(press_f, "f")
wn.onkeypress(press_j, "j")
wn.onkeypress(press_k, "k")
wn.onkeypress(press_l, "l")

wn.listen()
wn.update()
countdown()
trtl.mainloop()



