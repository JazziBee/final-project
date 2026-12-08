import pygame
import sys
import pygame_gui
import pygame.freetype
 
from pygame_gui.elements import UIButton
from pygame_gui.windows import UIColourPickerDialog
 

pygame.init()
 
pygame.display.set_caption('Color Picking App')

screen_width = 1200
screen_height = 1000
FONT = pygame.freetype.Font("Pangolin-Regular.ttf", 24)
SCREEN = pygame.display.set_mode((screen_width, screen_height))
color_width = 300
color_height = 250         
color1 = pygame.Color(255, 255, 255)
color2 = pygame.Color(255, 255, 255)
mixed_color1 = pygame.Color(255, 255, 255)
mixed_color2 = pygame.Color(255, 255, 255)
mixed_color3 = pygame.Color(255, 255, 255)
mixed_color4 = pygame.Color(255, 255, 255)
mixed_color5 = pygame.Color(255, 255, 255)
color_surface1 = pygame.Surface((color_width, color_height))
color_surface2 = pygame.Surface((color_width, color_height))
mixed_color_surface1 = pygame.Surface((color_width, color_height))
midpoints = 1
ui1 = True
ui2 = False

ui_manager = pygame_gui.UIManager((screen_width, screen_height), theme_path="style.json")
color_picker_manager = pygame_gui.UIManager((screen_width, screen_height), theme_path="style.json")
background = pygame.Surface((screen_width, screen_height))
background.fill("#44404c")


color_picker_button1 = UIButton(
    relative_rect=pygame.Rect(125, 475, 200, 40),
    text=f'pick color 1',
    manager=ui_manager,
    )                                     
color_picker_button2 = UIButton(
    relative_rect=pygame.Rect(325, 475, 200, 40),
    text='pick color 2',
    manager=ui_manager,
    )
midpoint_button1 = UIButton(
    relative_rect=pygame.Rect(125, 550, 400, 50),
    text=f'1 midpoint',
    manager=ui_manager,
    )  
midpoint_button2 = UIButton(
    relative_rect=pygame.Rect(125, 620, 400, 50),
    text=f'3 midpoints',
    manager=ui_manager,
    )    
midpoint_button3 = UIButton(
    relative_rect=pygame.Rect(125, 680, 400, 50),
    text=f'5 midpoints',
    manager=ui_manager,
    )                                 
 
clock = pygame.time.Clock()



def main(col_height, midpoints):          
    time_delta = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == color_picker_button1:
            color_picker_manager.clear_and_reset()
            color_button(color1)
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == color_picker_button2:
            color_picker_manager.clear_and_reset()
            color_button(color2)

        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == midpoint_button1:
            midpoints = 1
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == midpoint_button2:
            midpoints = 3
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == midpoint_button3:
            midpoints = 5

        if midpoints == 1:
            midpoint_button1.disable()
            midpoint_button2.enable()
            midpoint_button3.enable()
            col_height = 250
        elif midpoints == 3:
            midpoint_button2.disable()
            midpoint_button1.enable()
            midpoint_button3.enable()
            col_height = 250//1.5
            for num in range(0,3):
                mixed_color2[num] = round((round(color1[num]*0.75) + round(color2[num]*0.25)))
            for num in range(0,3):
                mixed_color3[num] = round((round(color1[num]*0.25) + round(color2[num]*0.75)))
        elif midpoints == 5:
            midpoint_button3.disable()
            midpoint_button1.enable()
            midpoint_button2.enable()
            col_height = 250//2.5
            for num in range(0,3):
                mixed_color2[num] = round((round(color1[num]*0.83) + round(color2[num]*0.17)))
            for num in range(0,3):
                mixed_color3[num] = round((round(color1[num]*0.67) + round(color2[num]*0.33)))
            for num in range(0,3):
                mixed_color4[num] = round((round(color1[num]*0.33) + round(color2[num]*0.67)))
            for num in range(0,3):
                mixed_color5[num] = round((round(color1[num]*0.17) + round(color2[num]*0.83)))

        for num in range(0,3):
            mixed_color1[num] = round((color1[num] + color2[num]) / 2)
        
        ui_manager.process_events(event)
        color_picker_manager.process_events(event)
        
    ui_manager.update(time_delta)
    color_picker_manager.update(time_delta)

    color_surface1.fill(color1)
    color_surface2.fill(color2)
    mixed_color_surface1.fill(mixed_color1)
    mixed_color_surface2.fill(mixed_color2)
    mixed_color_surface3.fill(mixed_color3)
    mixed_color_surface4.fill(mixed_color4)
    mixed_color_surface5.fill(mixed_color5)


    SCREEN.blit(background, (0, 0))
    draw_colors()
    if midpoints == 1:
        draw_text(color1, 100)
        draw_text(mixed_color1, 400)
        draw_text(color2, 700)
    elif midpoints == 3:
        draw_text(color1, 70)
        draw_text(mixed_color2, 250)
        draw_text(mixed_color1, 450)
        draw_text(mixed_color3, 650)
        draw_text(color2, 850)
    elif midpoints == 5:
        draw_text(color1, 35)
        draw_text(mixed_color2, 170)
        draw_text(mixed_color4, 300)
        draw_text(mixed_color1, 450)
        draw_text(mixed_color5, 600)
        draw_text(mixed_color3, 740)
        draw_text(color2, 880)
    
 
    ui_manager.draw_ui(SCREEN)
    color_picker_manager.draw_ui(SCREEN)
 
    pygame.display.update()

    return col_height, midpoints


def rgb_to_hex_conversion(r, g, b):
    return '#' + ('{:x}{:x}{:x}').format(r, g, b)

def color_button(col):
    color_picker = UIColourPickerDialog(
        pygame.Rect(10, 15, 600, 400),
        color_picker_manager,
        window_title="select color",
        initial_colour=col
        )

def draw_colors():
    if midpoints == 1:
        SCREEN.blit(color_surface1, (625, 75))
        SCREEN.blit(color_surface2, (625, 675))
        SCREEN.blit(mixed_color_surface1, (625, 375))
    if midpoints == 3:
        SCREEN.blit(color_surface1, (625, 25))
        SCREEN.blit(color_surface2, (625, 815))
        SCREEN.blit(mixed_color_surface1, (625, 425))
        SCREEN.blit(mixed_color_surface2, (625, 225))
        SCREEN.blit(mixed_color_surface3, (625, 620))
    if midpoints == 5:
        SCREEN.blit(color_surface1, (625, 35))
        SCREEN.blit(color_surface2, (625, 875))
        SCREEN.blit(mixed_color_surface1, (625, 445))
        SCREEN.blit(mixed_color_surface2, (625, 165))
        SCREEN.blit(mixed_color_surface3, (625, 300))
        SCREEN.blit(mixed_color_surface4, (625, 590))
        SCREEN.blit(mixed_color_surface5, (625, 735))

def draw_text(col, y):
    FONT.render_to(SCREEN, (950, y), f"({col[0]},{col[1]},{col[2]})", (0, 0, 0))
    FONT.render_to(SCREEN, (950, y + 40), f"({rgb_to_hex_conversion(col[0], col[1], col[2])})", (0, 0, 0))



color_button(color1)
    
while True:
    color_surface1 = pygame.Surface((color_width, color_height))
    color_surface2 = pygame.Surface((color_width, color_height))
    mixed_color_surface1 = pygame.Surface((color_width, color_height))
    mixed_color_surface2 = pygame.Surface((color_width, color_height))
    mixed_color_surface3 = pygame.Surface((color_width, color_height))
    mixed_color_surface4 = pygame.Surface((color_width, color_height))
    mixed_color_surface5 = pygame.Surface((color_width, color_height))

    if __name__ == "__main__":
        color_height, midpoints = main(color_height, midpoints)
