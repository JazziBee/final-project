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
mixed_color = pygame.Color(255, 255, 255)
color_surface1 = pygame.Surface((color_width, color_height))
color_surface2 = pygame.Surface((color_width, color_height))
mixed_color_surface = pygame.Surface((color_width, color_height))
midpoints = 1

ui_manager = pygame_gui.UIManager((screen_width, screen_height), theme_path="style.json")
background = pygame.Surface((screen_width, screen_height))
background.fill("#44404c")


color_picker_button1 = UIButton(
    relative_rect=pygame.Rect(625, 75, color_width/2, 30),
    text=f'pick color 1',
    manager=ui_manager,
    )                                     
color_picker_button2 = UIButton(
    relative_rect=pygame.Rect(625, 675, color_width/2, 30),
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
            color_button(color1)
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == color_picker_button2:
            color_button(color2)

        if event.type == pygame_gui.UI_WINDOW_CLOSE:
            color_picker_button1.enable()
            color_picker_button2.enable()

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
        elif midpoints == 3:
            midpoint_button2.disable()
            midpoint_button1.enable()
            midpoint_button3.enable()
        elif midpoints == 5:
            midpoint_button3.disable()
            midpoint_button1.enable()
            midpoint_button2.enable()

        for num in range(0,3):
            mixed_color[num] = (color1[num] + color2[num]) // 2
        
        ui_manager.process_events(event)
        
    ui_manager.update(time_delta)

    color_surface1.fill(color1)
    color_surface2.fill(color2)
    mixed_color_surface.fill(mixed_color)


    SCREEN.blit(background, (0, 0))
    SCREEN.blit(mixed_color_surface, (625, 375))
    SCREEN.blit(color_surface1, (625, 75))
    SCREEN.blit(color_surface2, (625, 675))
    FONT.render_to(SCREEN, (950, 100), f"({color1[0]},{color1[1]},{color1[2]})", (0, 0, 0))
    FONT.render_to(SCREEN, (950, 140), f"({rgb_to_hex_conversion(color1[0], color1[1], color1[2])})", (0, 0, 0))
    FONT.render_to(SCREEN, (950, 400), f"({mixed_color[0]},{mixed_color[1]},{mixed_color[2]})", (0, 0, 0))
    FONT.render_to(SCREEN, (950, 440), f"({rgb_to_hex_conversion(mixed_color[0], mixed_color[1], mixed_color[2])})", (0, 0, 0))
    FONT.render_to(SCREEN, (950, 700), f"({color2[0]},{color2[1]},{color2[2]})", (0, 0, 0))
    FONT.render_to(SCREEN, (950, 740), f"({rgb_to_hex_conversion(color2[0], color2[1], color2[2])})", (0, 0, 0))
    
 
    ui_manager.draw_ui(SCREEN)
 
    pygame.display.update()

    return col_height, midpoints


def rgb_to_hex_conversion(r, g, b):
    return '#' + ('{:x}{:x}{:x}').format(r, g, b)

def color_button(col):
    color_picker = UIColourPickerDialog(
        pygame.Rect(10, 15, 600, 400),
        ui_manager,
        window_title="select color",
        initial_colour=col,
        )
    color_picker_button1.disable()
    color_picker_button2.disable()

def create_midpoints():
    pass

color_button(color1)

while True:
    color_surface1 = pygame.Surface((color_width, color_height))
    color_surface2 = pygame.Surface((color_width, color_height))
    mixed_color_surface = pygame.Surface((color_width, color_height))

    if __name__ == "__main__":
        color_height, midpoints = main(color_height, midpoints)
