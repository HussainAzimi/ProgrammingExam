# This program will reciev two numbers as user inputs: starting  point and decrement.
# Uses a while loop to print numbers from the start to zero.
# Labels each number as even or odd.
# Error handling to avoid infinite loops or invalid input (e.g., negative decrement)


def print_odd_even(s_point, decrement):

    try:
        s_point = int(s_point)
        decrement = int(decrement)
    except ValueError:
        print("Please enter valid positive number.")
        return
    if decrement <= 0:
        print("Decrement must be Positive.")
        return

    while int(s_point) >= 0:
        print(f"{s_point} -> {'Even' if s_point % 2 == 0 else 'Odd'}")
        s_point -= decrement

    return s_point

user_input1 = input('Enter the start point: ')
user_input2 = input('Enter the decrement: ')

print_odd_even(user_input1, user_input2)
