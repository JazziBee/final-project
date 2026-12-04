import pygame
import sys
import pygame_gui
 
from pygame_gui.elements import UIButton
from pygame_gui.windows import UIColourPickerDialog
 

pygame.init()
 
pygame.display.set_caption('Color Picking App')
SCREEN = pygame.display.set_mode((800, 600))
 
ui_manager = pygame_gui.UIManager((800, 600))
background = pygame.Surface((800, 600))
background.fill("#3a3b3c")
color_picker_button = UIButton(relative_rect=pygame.Rect(-180, -60, 150, 30),
    text='pick color',
    manager=ui_manager,
    anchors={'left': 'right',
            'right': 'right',
            'top': 'bottom',
            'bottom': 'bottom'}) 
color_picker = None                                    
current_color = pygame.Color(0, 0, 0)
picked_color_surface = pygame.Surface((400, 400))
picked_color_surface.fill(current_color)
 
clock = pygame.time.Clock()
 
while True:
    time_delta = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == color_picker_button:
            color_picker = UIColourPickerDialog(pygame.Rect(160, 50, 420, 400),
                ui_manager,
                window_title="change color...",
                initial_colour=current_color)
            color_picker_button.disable()
        if event.type == pygame_gui.UI_COLOUR_PICKER_COLOUR_PICKED:
            current_color = event.colour
            picked_color_surface.fill(current_color)
        if event.type == pygame_gui.UI_WINDOW_CLOSE:
            color_picker_button.enable()
            color_picker = None
        
        ui_manager.process_events(event)
        
    ui_manager.update(time_delta)
 
    SCREEN.blit(background, (0, 0))
    SCREEN.blit(picked_color_surface, (200, 100))
 
    ui_manager.draw_ui(SCREEN)
 
    pygame.display.update()
 
