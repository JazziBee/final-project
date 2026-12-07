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
start_y = 75

ui_manager = pygame_gui.UIManager((screen_width, screen_height), theme_path="style.json")
background = pygame.Surface((screen_width, screen_height))
background.fill("#44404c")


color_picker_button1 = UIButton(
    relative_rect=pygame.Rect(625, start_y, color_width/2, 30),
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
            col_height = 250
        elif midpoints == 3:
            midpoint_button2.disable()
            midpoint_button1.enable()
            midpoint_button3.enable()
            col_height = 250//1.5
            for num in range(0,3):
                mixed_color2[num] = round((round(color1[num]*1.30) + round(color2[num]*0.70)) / 2)
            for num in range(0,3):
                mixed_color3[num] = round((round(color1[num]*0.70) + round(color2[num]*1.30)) / 2)
        elif midpoints == 5:
            midpoint_button3.disable()
            midpoint_button1.enable()
            midpoint_button2.enable()
            col_height = 250//2.5
            for num in range(0,3):
                mixed_color2[num] = round((round(color1[num]*1.50) + round(color2[num]*0.50)) / 2)
            for num in range(0,3):
                mixed_color3[num] = round((round(color1[num]*1.30) + round(color2[num]*0.70)) / 2)
            for num in range(0,3):
                mixed_color4[num] = round((round(color1[num]*0.70) + round(color2[num]*1.30)) / 2)
            for num in range(0,3):
                mixed_color5[num] = round((round(color1[num]*0.50) + round(color2[num]*1.50)) / 2)

        for num in range(0,3):
            mixed_color1[num] = round((color1[num] + color2[num]) / 2)
        
        ui_manager.process_events(event)
        
    ui_manager.update(time_delta)

    color_surface1.fill(color1)
    color_surface2.fill(color2)
    mixed_color_surface1.fill(mixed_color1)
    mixed_color_surface2.fill(mixed_color2)
    mixed_color_surface3.fill(mixed_color3)
    mixed_color_surface4.fill(mixed_color4)
    mixed_color_surface5.fill(mixed_color5)

    if midpoints == 1:
        SCREEN.blit(background, (0, 0))
        draw_colors()
        FONT.render_to(SCREEN, (950, 100), f"({color1[0]},{color1[1]},{color1[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 140), f"({rgb_to_hex_conversion(color1[0], color1[1], color1[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 400), f"({mixed_color1[0]},{mixed_color1[1]},{mixed_color1[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 440), f"({rgb_to_hex_conversion(mixed_color1[0], mixed_color1[1], mixed_color1[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 700), f"({color2[0]},{color2[1]},{color2[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 740), f"({rgb_to_hex_conversion(color2[0], color2[1], color2[2])})", (0, 0, 0))

    elif midpoints == 3:
        SCREEN.blit(background, (0, 0))
        draw_colors()
        FONT.render_to(SCREEN, (950, start_y), f"({color1[0]},{color1[1]},{color1[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 120), f"({rgb_to_hex_conversion(color1[0], color1[1], color1[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 250), f"({mixed_color2[0]},{mixed_color2[1]},{mixed_color2[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 290), f"({rgb_to_hex_conversion(mixed_color2[0], mixed_color2[1], mixed_color2[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 450), f"({mixed_color1[0]},{mixed_color1[1]},{mixed_color1[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 490), f"({rgb_to_hex_conversion(mixed_color1[0], mixed_color1[1], mixed_color1[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 650), f"({mixed_color3[0]},{mixed_color3[1]},{mixed_color3[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 690), f"({rgb_to_hex_conversion(mixed_color3[0], mixed_color3[1], mixed_color3[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 840), f"({color2[0]},{color2[1]},{color2[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 880), f"({rgb_to_hex_conversion(color2[0], color2[1], color2[2])})", (0, 0, 0))

    elif midpoints == 5:
        SCREEN.blit(background, (0, 0))
        draw_colors()
        FONT.render_to(SCREEN, (950, 35), f"({color1[0]},{color1[1]},{color1[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 75), f"({rgb_to_hex_conversion(color1[0], color1[1], color1[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 170), f"({mixed_color2[0]},{mixed_color2[1]},{mixed_color2[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 210), f"({rgb_to_hex_conversion(mixed_color2[0], mixed_color2[1], mixed_color2[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 300), f"({mixed_color4[0]},{mixed_color4[1]},{mixed_color4[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 340), f"({rgb_to_hex_conversion(mixed_color4[0], mixed_color4[1], mixed_color4[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 450), f"({mixed_color1[0]},{mixed_color1[1]},{mixed_color1[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 490), f"({rgb_to_hex_conversion(mixed_color1[0], mixed_color1[1], mixed_color1[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 600), f"({mixed_color5[0]},{mixed_color5[1]},{mixed_color5[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 640), f"({rgb_to_hex_conversion(mixed_color5[0], mixed_color5[1], mixed_color5[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 740), f"({mixed_color3[0]},{mixed_color3[1]},{mixed_color3[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 780), f"({rgb_to_hex_conversion(mixed_color3[0], mixed_color3[1], mixed_color3[2])})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 880), f"({color2[0]},{color2[1]},{color2[2]})", (0, 0, 0))
        FONT.render_to(SCREEN, (950, 920), f"({rgb_to_hex_conversion(color2[0], color2[1], color2[2])})", (0, 0, 0))
    
 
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
        initial_colour=col
        )
    # color_picker_button1.disable()
    # color_picker_button2.disable()

def draw_colors():
    if midpoints == 1:
        start_y = 75
        SCREEN.blit(color_surface1, (625, start_y))
        SCREEN.blit(color_surface2, (625, 675))
        SCREEN.blit(mixed_color_surface1, (625, 375))
    if midpoints == 3:
        start_y = 25
        SCREEN.blit(color_surface1, (625, start_y))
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
