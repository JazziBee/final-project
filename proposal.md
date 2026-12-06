# Title
Digital Color Blender

## Repository
<https://github.com/JazziBee/final-project.git>

## Description
This program will allow the user to pick two colors from a color picker and output the result of what those two colors would look like mixed, and, if possible, allow the user to choose how many colors/midpoints they want in between the two colors. This will act as a digital way to mix colors, similar to how you would traditonally on a paint palette, and will allow artists to visualize what two colors would look like if they were mixed, which would be helpful in creating a gradient in digital art.

## Features
- Color Picker
	- User will be able to pick two colors from a color wheel or color picker and be able to adjust their hue, saturation, and brightness using sliders.
- Chosen Color Display
	- The two colors chosen by the user will be displayed in a box/frame. The colors will update as the user adjusts them with the color picker/wheel and hue, saturation, and brightness sliders.
- Mixed Color Display
	- The resulting color from mixing the two colors will be displayed in a third box/frame and will display RGB values and possibly HSB values as well as the hex code. There will hopefully also be a drop down menu that allows the user to choose how many colors they want in between the two colors to create a gradient. 

## Challenges
- I will need to learn how to convert RGB to color hex codes (and possibly vice versa) and display these values next to the colors for more efficient access for the user; they can type the hexcode or RGB values into their drawing program to be able to use the exact blended color(s).
- I will need to figure out how to get the exact 50/50 blend of the two chosen colors and, if possible, the colors in between the chosen colors and the mixed color according to the desired midpoints/in between colors of the user. 
- I will need to create a color wheel or color picker with hue, saturation, and brightness sliders that will allow the user to change the colors of the two boxes which will result in one (or more) mixed colors in between them. 

## Outcomes
Ideal Outcome:
- The program will output a color picker, two boxes that the picked colors will be displayed in, and a box where the resulting mixed color of the two chosen colors will be displayed. Ideally, the user will also be able to choose how many colors they want in between the two chosen colors to create a gradient instead of having just one color that is the perfect mix of the two colors. 

Minimal Viable Outcome:
- I would say the bare essential would be that the program is able to pick colors, display them, and, even if rudimentary, be able to output a color that is a mix of the two colors. I think the absolute minimum viable outcome would be being able to mix the primary colors.

## Milestones

- Week 1
  1. Research the code/libraries that will be necessary to use in my program, specifically for the color picker first.
  2. Try to create a functional color picker. 

- Week 2
  1. Research and create a way to display the two colors that are picked, likely in a square frame. 
  2. Create a third frame to display the resulting color from mixing the two colors.

- Week N (Final)
  1. Figure out how to have the result be a mix of the two colors and be able to display it.
  2. Debug and add final touches, add text where necessary.