
import tkinter as tk
import re
from emoji import emojize
from decimal import Decimal
from math import pi

main_image = tk.Tk()
main_image.title("Area Calculator")
main_image.geometry("600x500")
main_image.config(bg="#000011")

guide = True

original_text = tk.Label(main_image, text="Welcome to the Area Calculator",\
font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=10)
original_text.pack(fill='x')

def app(copy_of_the_guide):

    def shapes(event):

        def square_1(event):
            def square_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="Goodbye!")

            def square_3(event):

                entry_3.pack_forget()
                app(copy_of_the_guide)

            if bool(re.search(r'\d+', entry_2.get())) == True or\
            bool(re.search(r'\d+\.\d+', entry_2.get())) == True:

                entry_2.pack_forget()

                result = Decimal(entry_2.get()) * Decimal(entry_2.get())
                copy_of_the_guide = False

                original_text.config(text=f"Your result is {result}",\
                font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
                original_text.pack()

                text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",\
                font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                text_1.pack()

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack()
                entry_3.bind("<Return>", square_2)

            else:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"),\
                font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack()
                entry_3.bind("<Return>", square_3)

        def rectangle_1(event):

            def rectangle_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="Goodbye!")

            def rectangle_3(event):

                entry_3.pack_forget()
                app(copy_of_the_guide)

            text_2 = entry_2.get()
            text_2 = text_2.split(',')

            if len(text_2) == 2:

                if (bool(re.search(r'\d+', text_2[0])) == True and bool(re.search(r'\d+', text_2[1])) == True) or\
                (bool(re.search(r'\d+\.\d+', text_2[0])) == True and bool(re.search(r'\d+\.\d+', text_2[1])) == True):

                    entry_2.pack_forget()
                    copy_of_the_guide = False

                    result = Decimal(text_2[0]) * Decimal(text_2[1])
                    original_text.config(text=f"Your result is {result}",\
                    font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
                    original_text.pack()

                    text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",\
                    font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", rectangle_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"),\
                    font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack()
                    entry_3.bind("<Return>", rectangle_3)

            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("The number of inputs does not match the required amount.\nTo try again, press Enter below :backhand_index_pointing_down:"), pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack()
                entry_3.bind("<Return>", rectangle_3)

        def triangle_1(event):

            def triangle_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="Goodbye!")

            def triangle_3(event):

                entry_3.pack_forget()
                app(copy_of_the_guide)

            text_2 = entry_2.get()
            text_2 = text_2.split(',')

            if len(text_2) == 2:

                if (bool(re.search(r'\d+', text_2[0])) == True and bool(re.search(r'\d+', text_2[1])) == True) or \
                (bool(re.search(r'\d+\.\d+', text_2[0])) == True and bool(re.search(r'\d+\.\d+', text_2[1])) == True):

                    entry_2.pack_forget()
                    result = Decimal(text_2[0]) * Decimal(text_2[1]) / Decimal("2")
                    copy_of_the_guide = False

                    original_text.config(text=f"Your result is {result}", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
                    text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",\
                    font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", triangle_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"),\
                    font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack()
                    entry_3.bind("<Return>", triangle_3)

            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("The number of inputs does not match the required amount.\nTo try again, press Enter below :backhand_index_pointing_down:"), pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack()
                entry_3.bind("<Return>", triangle_3)

        def circle(event):

            def circle_1_1(event):

                def circle_1_2(event):

                    if entry_4.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                        entry_4.pack_forget()
                        text_1.pack_forget()
                        app(copy_of_the_guide)

                    else:

                        entry_4.destroy()
                        text_1.destroy()
                        original_text.config(text="Goodbye!")

                def circle_1_3(event):

                    entry_4.pack_forget()
                    app(copy_of_the_guide)

                if bool(re.search(r'\d+', entry_3.get())) == True or\
                bool(re.search(r'\d+\.\d+', entry_3.get())) == True:

                    result = ((Decimal(entry_3.get()) / Decimal("2")) ** Decimal("2")) * Decimal(str(pi))
                    entry_3.pack_forget()
                    copy_of_the_guide = False

                    original_text.config(text=f"Your result is {result}", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
                    text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                    text_1.pack()

                    entry_4 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_4.pack(pady=5)
                    entry_4.bind("<Return>", circle_1_2)

                else:

                    copy_of_the_guide = False
                    entry_3.pack_forget()

                    original_text.config(text=emojize\
                    ("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"), pady=5)

                    entry_4 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_4.pack()
                    entry_4.bind("<Return>", circle_1_3)

            def circle_2_1(event):

                def circle_2_2(event):

                    if entry_4.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                        entry_4.pack_forget()
                        text_1.pack_forget()
                        app(copy_of_the_guide)

                    else:

                        entry_4.destroy()
                        text_1.destroy()
                        original_text.config(text="Goodbye!")

                def circle_2_3(event):

                    entry_4.pack_forget()
                    app(copy_of_the_guide)

                if bool(re.search(r'\d+', entry_3.get())) == True or\
                bool(re.search(r'\d+\.\d+', entry_3.get())) == True:

                    result = ((Decimal(entry_3.get()) / Decimal("2")) ** Decimal("2")) * Decimal("3.14")
                    entry_3.pack_forget()
                    copy_of_the_guide = False

                    original_text.config(text=f"Your result is {result}", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
                    text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                    text_1.pack()

                    entry_4 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_4.pack(pady=5)
                    entry_4.bind("<Return>", circle_2_2)

                else:

                    copy_of_the_guide = False
                    entry_3.pack_forget()

                    original_text.config(text=emojize\
                    ("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"), pady=5)

                    entry_4 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_4.pack()
                    entry_4.bind("<Return>", circle_2_3)

            if entry_2.get() == 'exact':

                entry_2.pack_forget()

                original_text.config(text=emojize("Please enter the number.\nClick here :backhand_index_pointing_down:"),\
                font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack(pady=5)
                entry_3.bind("<Return>", circle_1_1)

            elif entry_2.get() == 'approximate':

                entry_2.pack_forget()

                original_text.config(text=emojize("Please enter the number.\nClick here :backhand_index_pointing_down:"),\
                font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack(pady=5)
                entry_3.bind("<Return>", circle_2_1)

        def trapezoid_1(event):

            def trapezoid_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="Goodbye!")

            def trapezoid_3(event):

                entry_3.pack_forget()
                app(copy_of_the_guide)

            text_2 = entry_2.get()
            text_2 = text_2.split(',')

            if len(text_2) == 3:

                if (bool(re.search(r'\d+', text_2[0])) == True and bool(re.search(r'\d+', text_2[1])) == True and\
                bool(re.search(r'\d+', text_2[2])) == True) or (bool(re.search(r'\d+\.\d+', text_2[0])) == True and\
                bool(re.search(r'\d+\.\d+', text_2[1])) == True and bool(re.search(r'\d+\.\d+', text_2[2])) == True):

                    entry_2.pack_forget()
                    copy_of_the_guide = False
                    result = ((Decimal(text_2[2]) + Decimal(text_2[1])) * Decimal(text_2[0])) / Decimal("2")

                    original_text.config(text=f"Your result is {result}", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                    text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",\
                    font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", trapezoid_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"),\
                    font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack()
                    entry_3.bind("<Return>", trapezoid_3)

            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("The number of inputs does not match the required amount.\nTo try again, press Enter below :backhand_index_pointing_down:"), pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack()
                entry_3.bind("<Return>", trapezoid_3)

        def diamond_1(event):

            def diamond_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="Goodbye!")

            def diamond_3(event):

                entry_3.pack_forget()
                app(copy_of_the_guide)

            text_2 = entry_2.get()
            text_2 = text_2.split(',')

            if len(text_2) == 2:

                if (bool(re.search(r'\d+', text_2[0])) == True and bool(re.search(r'\d+', text_2[1])) == True) or\
                (bool(re.search(r'\d+\.\d+', text_2[0])) == True and bool(re.search(r'\d+\.\d+', text_2[1])) == True):

                    entry_2.pack_forget()
                    result = (Decimal(text_2[0]) * Decimal(text_2[1])) / Decimal("2")
                    copy_of_the_guide = False

                    original_text.config(text=f"Your result is {result}", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
                    text_1 = tk.Label(text="Would you like to use the application again?\nType 'yes' to continue.",\
                    font=("Courier New", 18, "bold"), pady=5, bg="#000011", fg="#AAFFFF")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", diamond_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("Sorry, I couldn't process that. Please try again.\nTo try again, press Enter below :backhand_index_pointing_down:"),\
                    font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

                    entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                    entry_3.pack()
                    entry_3.bind("<Return>", diamond_3)
            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("The number of inputs does not match the required amount.\nTo try again, press Enter below :backhand_index_pointing_down:"), pady=5)

                entry_3 = tk.Entry(width=60, font=("Courier New", 15), bg="#222222", justify="center", fg="#AADDFF")
                entry_3.pack()
                entry_3.bind("<Return>", diamond_3)

        if bool(re.search('square', entry_1.get(), re.IGNORECASE)) == True or\
        bool(re.search('1', entry_1.get())) == True or\
        bool(re.search('۱', entry_1.get())) == True:

            subtext.pack_forget()
            sub_text_1.pack_forget()
            sub_text_2.pack_forget()
            sub_text_3.pack_forget()
            sub_text_4.pack_forget()
            sub_text_5.pack_forget()
            sub_text_6.pack_forget()
            entry_1.pack_forget()

            original_text.config(text=emojize("Please enter the number.\nClick here :backhand_index_pointing_down:"),\
            font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

            entry_2 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>" , square_1)

        elif bool(re.search('rectangle', entry_1.get(), re.IGNORECASE)) == True or\
        bool(re.search('2', entry_1.get())) == True or\
        bool(re.search('۲', entry_1.get())) == True:

            subtext.pack_forget()
            sub_text_1.pack_forget()
            sub_text_2.pack_forget()
            sub_text_3.pack_forget()
            sub_text_4.pack_forget()
            sub_text_5.pack_forget()
            sub_text_6.pack_forget()
            entry_1.pack_forget()

            original_text.config(text=emojize("Please enter two numbers (for example: 10,20).\nClick here :backhand_index_pointing_down:"),\
            font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

            entry_2 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", rectangle_1)

        elif bool(re.search('triangle', entry_1.get(), re.IGNORECASE)) == True or\
        bool(re.search('3', entry_1.get())) == True or\
        bool(re.search('۳', entry_1.get())) == True:

            subtext.pack_forget()
            sub_text_1.pack_forget()
            sub_text_2.pack_forget()
            sub_text_3.pack_forget()
            sub_text_4.pack_forget()
            sub_text_5.pack_forget()
            sub_text_6.pack_forget()
            entry_1.pack_forget()

            original_text.config(text=emojize("Please enter two numbers (for example: 10,20).\nClick here :backhand_index_pointing_down:"),\
            font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)
            entry_2 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
            entry_2.pack(pady=5)

            entry_2.bind("<Return>", triangle_1)

        elif bool(re.search('circle', entry_1.get(), re.IGNORECASE)) == True or\
        bool(re.search('4', entry_1.get())) == True or\
        bool(re.search('۴', entry_1.get())) == True:

            subtext.pack_forget()
            sub_text_1.pack_forget()
            sub_text_2.pack_forget()
            sub_text_3.pack_forget()
            sub_text_4.pack_forget()
            sub_text_5.pack_forget()
            sub_text_6.pack_forget()
            entry_1.pack_forget()

            original_text.config(text=emojize("Would you like an exact or approximate result?\nClick here :backhand_index_pointing_down:"),\
            font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

            entry_2 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", circle)

        elif bool(re.search('trapezoid', entry_1.get(), re.IGNORECASE)) == True or\
        bool(re.search('5', entry_1.get())) == True or\
        bool(re.search('۵', entry_1.get())) == True:

            subtext.pack_forget()
            sub_text_1.pack_forget()
            sub_text_2.pack_forget()
            sub_text_3.pack_forget()
            sub_text_4.pack_forget()
            sub_text_5.pack_forget()
            sub_text_6.pack_forget()
            entry_1.pack_forget()

            original_text.config(text=emojize("Please enter three numbers.\n(For example: 20 (longer base), 15 (shorter base), 5 (height)\nFormat: 5,15,20 or 5,20,15)\nClick here :backhand_index_pointing_down:"),\
            font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

            entry_2 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", trapezoid_1)

        elif bool(re.search('rhombus', entry_1.get(), re.IGNORECASE)) == True or\
        bool(re.search('6', entry_1.get())) == True or\
        bool(re.search('۶', entry_1.get())) == True:

            subtext.pack_forget()
            sub_text_1.pack_forget()
            sub_text_2.pack_forget()
            sub_text_3.pack_forget()
            sub_text_4.pack_forget()
            sub_text_5.pack_forget()
            sub_text_6.pack_forget()
            entry_1.pack_forget()

            original_text.config(text=emojize("Please enter two numbers (for example: 10,20).\nClick here :backhand_index_pointing_down:"),\
            font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=5)

            entry_2 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", diamond_1)

    if copy_of_the_guide == True:

        original_text.config(text="Welcome to the Area Calculator", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=10)

    elif copy_of_the_guide == False:

        original_text.config(text="Please enter your desired shape", font=("Courier New", 20, "bold"), bg="#000011", fg="#AAFFFF", pady=10)

    entry_1 = tk.Entry(main_image, font=("Courier New", 15), bg="#222222", fg="#AADDFF", justify="center", width=60)
    entry_1.pack(pady=5)
    entry_1.bind("<Return>", shapes)

    subtext = tk.Label(main_image, text="Which shape would you like to calculate the area of?", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    subtext.pack(anchor="center", padx=20, pady=10)

    sub_text_1 = tk.Label(main_image, text="1. Square", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    sub_text_1.pack(anchor="center", padx=20, pady=(0, 10))

    sub_text_2 = tk.Label(main_image, text="2. Rectangle", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    sub_text_2.pack(anchor="center", padx=20, pady=(0, 10))

    sub_text_3 = tk.Label(main_image, text="3. Triangle", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    sub_text_3.pack(anchor="center", padx=20, pady=(0, 10))

    sub_text_4 = tk.Label(main_image, text="4. Circle", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    sub_text_4.pack(anchor="center", padx=20, pady=(0, 10))

    sub_text_5 = tk.Label(main_image, text="5. Trapezoid", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    sub_text_5.pack(anchor="center", padx=20, pady=(0, 10))

    sub_text_6 = tk.Label(main_image, text="6. Rhombus", font=("Courier New", 16, "bold"), bg="#000011", fg="#AAFFFF")
    sub_text_6.pack(anchor="center", padx=20, pady=(0, 10))

app(guide)
main_image.mainloop()
