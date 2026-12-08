# Digital Color Blender

## Demo
Demo Video: <https://youtu.be/Y_2E7wazq2Q>

## GitHub Repository
GitHub Repo: <https://github.com/JazziBee/final-project.git>

## Description
This project serves as a digital color blender that blends two colors chosen by the user with 1, 3, or 5 midpoints. The color picker allows the user to choose a color by picking it in a box and/or using the HSV (hue, saturation, value) and RGB (red, green, blue) sliders. The colors are then displayed in boxes that adjust as the color picked by the user adjusts and are able to blend further with the 3 and 5 midpoint options. The program displays RGB values and Hexcodes that update whenever a color is adjusted to allow the user to be able to choose the exact same colors in their art. 

The files in my repository include the project.py file, the requirements.txt file, this README.md file, as well as some extra files for the text and font: the style.json file and the file of the font I chose, Pangolin-Regular.ttf. The project.py file contains the entire python code of my project which is done using pygame, the requirements.txt file lists all four of the 3rd party libraries I used in my code, and the style.json and Pangolin-Regular.ttf files make up the style and font for the text I used to display the RGB and Hexcode values for each color.

To improve upon this code, I could have included a way to copy the Hexcodes and possibly the RGB values to the user's clipboard to allow them to paste them into their art program and for easier access to the colors. I could have also averaged the colors a bit better, possibly using exponential system, as the way humans perceive color is different than the way computer screens display them, so it gets quite complex. Another thing I could have done for a more streamlined color selection but could not figure out would be to have the color boxes able to be clicked on to change the colors directly instead of having to press the "pick color 1" and "pick color 2" buttons to do so. These few adjustments would make the program better, but were not within my capabilities to achieve just yet.