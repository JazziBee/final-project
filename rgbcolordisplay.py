import pygame,os
import sys

os.system('clear')

def col_input():
    while True:
        try:
            color = int(input(" > "))
            if color not in range(0,256):
                raise ValueError
            else:
                return color
        except:
            print("please enter a number between (0-255)")

print("Color 1")
col1 = col_input()
col2 = col_input()
col3 = col_input()
print(f"({col1},{col2},{col3})")
col4 = col_input()
col5 = col_input()
col6 = col_input()
print(f"({col4},{col5},{col6})")

screen = pygame.display.set_mode((500,500))

run = True
while run:

    rgb = ((col1+col4)//2,(col2+col5)//2,(col3+col6)//2)

    screen.fill(color=rgb)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.update()


pygame.quit()