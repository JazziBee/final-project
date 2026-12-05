import pygame
import sys
import pygame_gui
 
from pygame_gui.elements import UIButton
from pygame_gui.windows import UIColourPickerDialog
 

pygame.init()
 
pygame.display.set_caption('Color Picking App')

screen_width = 1200
screen_height = 1000
color_width = 300
color_height = 250
SCREEN = pygame.display.set_mode((screen_width, screen_height))
selected_color = 0
color1 = None
color2 = None


 
ui_manager = pygame_gui.UIManager((screen_width, screen_height))
background = pygame.Surface((screen_width, screen_height))
background.fill("#3a3b3c")
color_picker_button1 = UIButton(
    relative_rect=pygame.Rect(800, 75, color_width/2, 30),
    text='pick color',
    manager=ui_manager,
    )                                     
current_color = pygame.Color(255, 255, 255)
color_picker = None
color_picker_button2 = UIButton(
    relative_rect=pygame.Rect(800, 675, color_width/2, 30),
    text='pick color',
    manager=ui_manager,
    ) 
color_picker = None 
current_color = pygame.Color(255, 255, 255)

color_surface1 = pygame.Surface((color_width, color_height))
color_surface1.fill(current_color)

color_surface2 = pygame.Surface((color_width, color_height))
color_surface2.fill(current_color)

mixed_color_surface = pygame.Surface((color_width, color_height))
mixed_color_surface.fill(current_color)


 
clock = pygame.time.Clock()
 
while True:
    time_delta = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == color_picker_button1:
            color_picker = UIColourPickerDialog(
                pygame.Rect(160, 50, 420, 400),
                ui_manager,
                window_title="change color...",
                initial_colour=current_color
                )
            selected_color = 0
            #color_picker_button1.disable()
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == color_picker_button2:
            color_picker = UIColourPickerDialog(
                pygame.Rect(160, 50, 420, 400),
                ui_manager,
                window_title="change color...",
                initial_colour=current_color
                )
            selected_color = 1
            #color_picker_button2.disable()

        if event.type == pygame_gui.UI_COLOUR_PICKER_COLOUR_PICKED:
            if selected_color == 0:
                color1 = event.colour
                color_surface1.fill(color1)
            if selected_color == 1:
                color2 = event.colour
                color_surface2.fill(color2)
            #mixed_color_surface.fill(current_color)

        # if event.type == pygame_gui.UI_WINDOW_CLOSE:
        #     color_picker_button1.enable()
        #     color_picker = None
        
        ui_manager.process_events(event)
        
        
    ui_manager.update(time_delta)
 
    SCREEN.blit(background, (0, 0))
    SCREEN.blit(mixed_color_surface, (800, 375))
    SCREEN.blit(color_surface1, (800, 75))
    SCREEN.blit(color_surface2, (800, 675))
 
    ui_manager.draw_ui(SCREEN)
 
    pygame.display.update()
 
