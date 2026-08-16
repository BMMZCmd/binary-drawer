###########################
###########################
## Binary Drawer - Main Application
'''
This is the main script for the Binary Drawer application. It allows users to draw binary patterns using an 8x8 grid of buttons.

Usage:
- Click on a button to toggle its state between 0 and 1.
- The button colors represent the binary states: white for 0 and green for 1.
- Use the Clear All button to reset the grid and clear the drawing.

Features:
- Open and save drawings in Binary Drawer Files (*.bd).
- The application supports DPI scaling on compatible systems.
- Binary Drawer files are validated before being loaded.
'''
###########################
###########################

import logging
import tkinter as tk
import ctypes
import tkinter.filedialog as fd
from tkinter import messagebox

pixels = 8

logging.basicConfig(
    filename='log.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def open_file():
    filetypes = (
        ('Binary Drawer Files', '*.bd'),
    )

    filename = fd.askopenfilename(
        title='Open a file',
        initialdir='/',
        filetypes=filetypes
    )

    if filename:
        try:
            with open(filename, 'r') as file:
                content = file.read()

            if update_button_states(content):
                logging.info('file opened: %s', filename)

        except OSError as error:
            logging.error('failed to open file: %s', error)
            messagebox.showerror(
                'Open Error',
                f'Could not open the file\n\n{error}'
            )


def save_file():
    global current_file

    if current_file:
        try:
            button_states = get_button_states()

            with open(current_file, 'w') as file:
                file.write(button_states)

            logging.info('file saved: %s', current_file)

        except OSError as error:
            logging.error('failed to save file: %s', error)
            messagebox.showerror(
                'Save Error',
                f'Could not save the file\n\n{error}'
            )
    else:
        save_file_as()


def save_file_as():
    filetypes = (
        ('Binary Drawer Files', '*.bd'),
    )

    filename = fd.asksaveasfilename(
        title='Save file as',
        initialdir='/',
        filetypes=filetypes,
        defaultextension='.bd'
    )

    if filename:
        global current_file
        current_file = filename

        try:
            button_states = get_button_states()

            with open(filename, 'w') as file:
                file.write(button_states)

            logging.info('file saved as: %s', filename)

        except OSError as error:
            logging.error('failed to save file: %s', error)
            messagebox.showerror(
                'Save Error',
                f'Could not save the file\n\n{error}'
            )


def clear_all():
    for i in range(pixels):
        for j in range(pixels):
            buttons[i][j].config(bg='white')
            cell_labels[i][j].config(text='0')


def fill_all():
    for i in range(pixels):
        for j in range(pixels):
            buttons[i][j].config(bg='green')
            cell_labels[i][j].config(text='1')


def button_click_handler(button, cell_labels, row, column):
    if button['bg'] == 'white':
        button.config(bg='green')
        cell_labels[row][column].config(text='1')
        logging.info('clicked')
    else:
        button.config(bg='white')
        cell_labels[row][column].config(text='0')


def create_table(root, rows, columns):
    table_frame = tk.Frame(root, bg='#222b38')
    table_frame.pack(side=tk.LEFT)

    label_font = ('Arial', 50)

    cell_labels = []

    for i in range(rows):
        row_labels = []

        for j in range(columns):
            label = tk.Label(
                table_frame,
                text='0',
                font=label_font,
                fg='white',
                bg='#222b38'
            )

            label.grid(row=i, column=j)
            row_labels.append(label)

        cell_labels.append(row_labels)

    return cell_labels


def get_button_states():
    button_states = ''

    for row in buttons:
        for button in row:
            if button['bg'] == 'white':
                button_states += '0'
            else:
                button_states += '1'

        button_states += '\n'

    return button_states


def validate_button_states(button_states):
    rows = button_states.strip().split('\n')

    # Check the number of rows
    if len(rows) != pixels:
        return False, f'A Binary Drawer file must contain exactly {pixels} rows'

    # Check every row
    for row_number, row in enumerate(rows, start=1):

        # Check row length
        if len(row) != pixels:
            return False, (
                f'Row {row_number} must contain exactly {pixels} characters'
            )

        # Check characters
        for column_number, state in enumerate(row, start=1):
            if state not in ('0', '1'):
                return False, (
                    f'Invalid character at row {row_number}, '
                    f'column {column_number}: {state}'
                )

    return True, ''


def update_button_states(button_states):
    valid, error_message = validate_button_states(button_states)

    if not valid:
        logging.warning(
            'invalid Binary Drawer file: %s',
            error_message
        )

        messagebox.showerror(
            'Invalid Binary Drawer File',
            error_message
        )

        return False

    rows = button_states.strip().split('\n')

    for i, row in enumerate(rows):
        for j, state in enumerate(row):

            if state == '0':
                buttons[i][j].config(bg='white')
                cell_labels[i][j].config(text='0')

            elif state == '1':
                buttons[i][j].config(bg='green')
                cell_labels[i][j].config(text='1')

    return True


def about_window():
    about = tk.Toplevel(root)

    about.title('About Binary Drawer')
    about.resizable(False, False)
    about.configure(bg='#222b38')

    about_text = tk.Label(
        about,
        text=(
            'The Binary Drawer is a simple yet powerful application '
            'for binary drawing.\n\n'
            'It provides a grid-based canvas where users can toggle '
            'the binary states of individual cells to create binary art.\n\n'
            'The app offers features like saving and opening drawings, '
            'with support for the Binary Drawer file format (.bd).\n\n'
            'It also includes convenient options like Clear All and '
            'Fill All.\n\n'
            'Experience the joy of binary art with Binary Drawer.'
        ),
        fg='white',
        bg='#222b38',
        justify='left'
    )

    about_text.pack(padx=20, pady=20)


logging.info('app started:....')

root = tk.Tk()
root.state('zoomed')
root.configure(bg='#222b38')
root.title('Binary Drawer Version 0.1.6')


# Set DPI awareness
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except AttributeError:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except AttributeError:
        pass


# Create a frame to hold the buttons
frame = tk.Frame(root, bg='#222b38')
frame.pack(side=tk.RIGHT, padx=10, pady=10)


# Create the table
cell_labels = create_table(root, pixels, pixels)


# Button size
h = 5
w = h * 2

buttons = []

for i in range(pixels):
    button_row = []

    for j in range(pixels):
        logging.info('bin active created:....')

        button = tk.Button(
            frame,
            width=w,
            height=h,
            bg='white'
        )

        button.grid(row=i, column=j)

        button.config(
            command=lambda b=button, r=i, c=j:
            button_click_handler(b, cell_labels, r, c)
        )

        button_row.append(button)

    buttons.append(button_row)


# Create Clear All button
clear_button = tk.Button(
    root,
    text='Clear All',
    command=clear_all,
    fg='white',
    bg='black'
)

clear_button.pack(side=tk.BOTTOM, pady=10)


# Create Fill All button
fill_button = tk.Button(
    root,
    text='Fill All',
    command=fill_all,
    fg='white',
    bg='black'
)

fill_button.pack(side=tk.BOTTOM, pady=10)


# Create menu bar
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)


# File menu
file_menu = tk.Menu(menu_bar, tearoff=0)

menu_bar.add_cascade(
    label='File',
    menu=file_menu
)

file_menu.add_command(
    label='Open',
    command=open_file
)

file_menu.add_command(
    label='Save',
    command=save_file
)

file_menu.add_command(
    label='Save As',
    command=save_file_as
)

file_menu.add_separator()

file_menu.add_command(
    label='Exit',
    command=root.quit
)


# About menu
about_menu = tk.Menu(menu_bar, tearoff=0)

menu_bar.add_cascade(
    label='About',
    menu=about_menu
)

about_menu.add_command(
    label='About',
    command=about_window
)


current_file = None

root.mainloop()