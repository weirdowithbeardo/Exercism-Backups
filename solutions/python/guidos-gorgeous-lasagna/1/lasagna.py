"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO: define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 0

#TODO: Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(elapsed_bake_time):

    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    remaining_bake_time = EXPECTED_BAKE_TIME - elapsed_bake_time
    return remaining_bake_time
#TODO: Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.
def preparation_time_in_minutes(number_of_layers):


    """Calculate preparation time per layer.

    :param number of layers: int - number of layers to prepare.
    :return: int - total preparation time (in minutes) derived from 'minutes per layer'.

    Function that takes the number of layers the lasagna will have and multiplies the value
    by how many layers need to be prepared as defined by 'minutes per layer'.
    """
    minutes_per_layer = 2
    total_preparation_time = minutes_per_layer * number_of_layers
    return total_preparation_time
#TODO: define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):

    """Calculate the total time spent baking.

    :param 1 number_of_layers: int - The number of layers to be baked.
    :param 2 elapsed_bake_time: int - The total time spent baking.
    :return: int - elapsed_time_in_minutes sum of the two parameters.

    Function that takes the total time spent preparing and baking the lasagna returning
    the value in minutes.
    """
    layer_preparation = preparation_time_in_minutes(number_of_layers)
    elapsed_time_in_minutes = layer_preparation + elapsed_bake_time
    return elapsed_time_in_minutes
# TODO: Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
