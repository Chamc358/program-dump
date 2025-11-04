from graphix import Window, Text, Point

def personal_greeting():
    name = input("Enter your name: ")
    print("Hello " + name + ", nice to see you!")
    

def formal_name():
    first_name = input("Enter first name: ")
    family_name = input("Enter surname: ")
    print(first_name[0:1] + "." + family_name)


#3
    

def generate_email():
    first = input("Enter first name: ")
    surname = input("Enter second name: ")
    year = input("Enter year of entry: ")
    
    first = first.lower()
    surname = surname.lower()
    
    print(surname[0:3]+"."+first[0]+"."+year[2:]+"@myport.ac.uk")
    

def grade_test():
    grades = "FFFFCCBBAAA"
    score = int(input("Enter score: "))
    print("Your grade is: "+(grades[score]))
    

def graphic_letters():
    MAX = 600
    word = input("Enter a word: ")
    win = Window("New Window", MAX, MAX)
    
    instructions = Text(Point(250, 20), "Click to add each letter")
    instructions.draw(win)
    
    for character in word:
        click_point = win.get_mouse()
        text = Text(click_point, character)
        text.size = 30
        text.draw(win)
        
        
    win.get_mouse()
    win.close()


def sing_a_song():
    word = input("Enter a word: ")
    lines = int(input("Enter number of lines: "))
    repeat = int(input("Enter number of repeats: "))
    
    for i in range(lines):
        print((word + "  ") * repeat)
            
            
def exchange_table():
    euros_to_pounds = 1/1.17
    for i in range(0, 21):
        conversion = round(euros_to_pounds*i, 2)
        print(conversion, i)
        

def make_initialism():
    phrase = input("Enter a phrase: ")
    split = phrase.split()
    final = []
    for words in split:
        letter = words[0]
        letter.upper()
        final.append(letter)
    print("".join(final))
    

def file_in_caps():
    file_name = input("Enter file name: ")
    inside = open(file_name, "r")
    contents = inside.read()
    print(contents.upper())
    

def total_spending():
    inside = open("spending.txt", "r")
    total = 0
    for line in inside:
        total += float(line.strip())
    print("Total spent:",total)


def name_to_number():
    name = input("Enter your name: ")
    name = name.lower()
    letters = "abcdefghijklmnopqrstuvwxyz"
    total = 0
    for char in name:
        total += letters.index(char) + 1
        
    print(total)    
    
"""    
def rainfall_chart():
    MAX = 600
    win = Window("New Window", MAX, MAX)
    box_height = 30
    box_width = 30
    
    tl = 100,100
    br = 
    
    inside = open("rainfall.txt", "r")
    for line in inside:
        group = line.split()
        city = group[0]
        rainfall = int(group[1])
        print(city, ("*") * rainfall)
        city.draw(win)
  """      
        
from graphix import Window, Point, Rectangle, Text

def rainfall_graphics():
    win = Window("Rainfall Chart", 800, 400)

    # Starting point for bars
    start_x = 80
    base_y = 350
    bar_width = 40
    gap = 20

    # Read data from file
    inside = open("rainfall.txt", "r")
    lines = inside.readlines()
    inside.close()

    # Find biggest rainfall to fit bars nicely
    max_rain = max(int(line.split()[1]) for line in lines)
    scale = 200 / max_rain   # tallest bar will be about 200 pixels

    # Draw one bar per line
    for i, line in enumerate(lines):
        city, rain = line.split()
        rain = int(rain)
        height = rain * scale

        # Coordinates for each bar
        x1 = start_x + i * (bar_width + gap)
        y1 = base_y - height
        x2 = x1 + bar_width
        y2 = base_y

        # Draw bar
        bar = Rectangle(Point(int(x1), int(y1)), Point(int(x2), int(y2)))
        bar.fill_colour = "blue"
        bar.draw(win)

        # City name under bar
        label = Text(Point(int((x1 + x2)/2), base_y + 15), city)
        label.draw(win)

    # Wait for click to close
    message = Text(Point(300, 30), "Click to close")
    message.draw(win)
    win.get_mouse()
    win.close()

rainfall_graphics()



    
    
        
        
        
        
        
        
        
        
        

