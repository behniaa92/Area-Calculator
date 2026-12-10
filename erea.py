import tkinter as tk
import re
from emoji import emojize
from decimal import Decimal
from math import pi

main_image = tk.Tk()
main_image.title("برنامه ی حساب مساحت")
main_image.geometry("600x500")
main_image.config(bg="#000011")

guide = True

original_text = tk.Label(main_image, text="سلام به برنامه خوش آمدید",\
font=("Arial", 20), bg="#000011", pady=10)
original_text.pack(fill='x')

def app(copy_of_the_guide):

    def shapes(event):

        def square_1(event):

            def square_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'اره', 'بلی']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="پس خداحافظ")

            def square_3(event):

                entry_3.pack_forget()
                app(copy_of_the_guide)

            if bool(re.search(r'\d+', entry_2.get())) == True or\
            bool(re.search(r'\d+\.\d+', entry_2.get())) == True:

                entry_2.pack_forget()

                result = Decimal(entry_2.get()) * Decimal(entry_2.get())
                copy_of_the_guide = False

                original_text.config(text=f"عدد مورد نظر شما {result} می باشد",\
                font=("Arial", 20), bg="#000011", pady=5)
                original_text.pack()

                text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",\
                font=("Arial", 18), pady=5, bg="#000011")
                text_1.pack()

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack()
                entry_3.bind("<Return>", square_2)

            else:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"),\
                font=("Arial", 20), bg="#000011", pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack()
                entry_3.bind("<Return>", square_3)

        def rectangle_1(event):

            def rectangle_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'آره', 'بلی', 'اره', 'اری', 'آری']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="پس خداحافظ")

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
                    original_text.config(text=f"عدد مورد نظر شما {result} می باشد",\
                    font=("Arial", 20), bg="#000011", pady=5)
                    original_text.pack()

                    text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",\
                    font=("Arial", 18), pady=5, bg="#000011")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", rectangle_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"),\
                    font=("Arial", 20), bg="#000011", pady=5)

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack()
                    entry_3.bind("<Return>", rectangle_3)

            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("متاسفانه تعداد متغیر ها با تعداد مورد نیاز همخوانی ندارد\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"), pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack()
                entry_3.bind("<Return>", rectangle_3)

        def triangle_1(event):

            def triangle_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'آره', 'بلی', 'اره', 'اری', 'آری']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="پس خداحافظ")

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

                    original_text.config(text=f"عدد مورد نظر شما {result} می باشد", font=("Arial", 20), bg="#000011", pady=5)
                    text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",\
                    font=("Arial", 18), pady=5, bg="#000011")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", triangle_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"),\
                    font=("Arial", 20), bg="#000011", pady=5)

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack()
                    entry_3.bind("<Return>", triangle_3)

            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("متاسفانه تعداد متغیر ها با تعداد مورد نیاز همخوانی ندارد\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"), pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack()
                entry_3.bind("<Return>", triangle_3)

        def circle(event):

            def circle_1_1(event):

                def circle_1_2(event):

                    if entry_4.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'آره', 'بلی', 'اره', 'اری', 'آری']:

                        entry_4.pack_forget()
                        text_1.pack_forget()
                        app(copy_of_the_guide)

                    else:

                        entry_4.destroy()
                        text_1.destroy()
                        original_text.config(text="پس خداحافظ")

                def circle_1_3(event):

                    entry_4.pack_forget()
                    app(copy_of_the_guide)

                if bool(re.search(r'\d+', entry_3.get())) == True or\
                bool(re.search(r'\d+\.\d+', entry_3.get())) == True:

                    result = ((Decimal(entry_3.get()) / Decimal("2")) ** Decimal("2")) * Decimal(str(pi))
                    entry_3.pack_forget()
                    copy_of_the_guide = False

                    original_text.config(text=f"عدد مورد نظر شما {result} می باشد", font=("Arial", 20), bg="#000011", pady=5)
                    text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",font=("Arial", 18), pady=5, bg="#000011")
                    text_1.pack()

                    entry_4 = tk.Entry(width=60, bg="#222222")
                    entry_4.pack(pady=5)
                    entry_4.bind("<Return>", circle_1_2)

                else:

                    copy_of_the_guide = False
                    entry_3.pack_forget()

                    original_text.config(text=emojize\
                    ("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"), pady=5)

                    entry_4 = tk.Entry(width=60, bg="#222222")
                    entry_4.pack()
                    entry_4.bind("<Return>", circle_1_3)

            def circle_2_1(event):

                def circle_2_2(event):

                    if entry_4.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'آره', 'بلی', 'اره', 'اری', 'آری']:

                        entry_4.pack_forget()
                        text_1.pack_forget()
                        app(copy_of_the_guide)

                    else:

                        entry_4.destroy()
                        text_1.destroy()
                        original_text.config(text="پس خداحافظ")

                def circle_2_3(event):

                    entry_4.pack_forget()
                    app(copy_of_the_guide)

                if bool(re.search(r'\d+', entry_3.get())) == True or\
                bool(re.search(r'\d+\.\d+', entry_3.get())) == True:

                    result = ((Decimal(entry_3.get()) / Decimal("2")) ** Decimal("2")) * Decimal("3.14")
                    entry_3.pack_forget()
                    copy_of_the_guide = False

                    original_text.config(text=f"عدد مورد نظر شما {result} می باشد", font=("Arial", 20), bg="#000011", pady=5)
                    text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",\
                    font=("Arial", 18), pady=5, bg="#000011")
                    text_1.pack()

                    entry_4 = tk.Entry(width=60, bg="#222222")
                    entry_4.pack(pady=5)
                    entry_4.bind("<Return>", circle_2_2)

                else:

                    copy_of_the_guide = False
                    entry_3.pack_forget()

                    original_text.config(text=emojize\
                    ("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"), pady=5)

                    entry_4 = tk.Entry(width=60, bg="#222222")
                    entry_4.pack()
                    entry_4.bind("<Return>", circle_2_3)

            if entry_2.get() == 'دقیق':

                entry_2.pack_forget()

                original_text.config(text=emojize("خب عددت را وارد کن\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
                font=("Arial", 20), bg="#000011", pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack(pady=5)
                entry_3.bind("<Return>", circle_1_1)

            elif entry_2.get() == 'تقریبی':

                entry_2.pack_forget()

                original_text.config(text=emojize("خب عددت را وارد کن\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
                font=("Arial", 20), bg="#000011", pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack(pady=5)
                entry_3.bind("<Return>", circle_2_1)

        def trapezoid_1(event):

            def trapezoid_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'آره', 'بلی', 'اره', 'اری', 'آری']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="پس خداحافظ")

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

                    original_text.config(text=f"عدد مورد نظر شما {result} می باشد", font=("Arial", 20), bg="#000011", pady=5)

                    text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",\
                    font=("Arial", 18), pady=5, bg="#000011")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", trapezoid_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"),\
                    font=("Arial", 20), bg="#000011", pady=5)

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack()
                    entry_3.bind("<Return>", trapezoid_3)

            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("متاسفانه تعداد متغیر ها با تعداد مورد نیاز همخوانی ندارد\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"), pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack()
                entry_3.bind("<Return>", trapezoid_3)

        def diamond_1(event):

            def diamond_2(event):

                if entry_3.get() in ['are', 'Are', 'ARE', 'yes', 'Yes', 'YES', 'بله', 'آره', 'بلی', 'اره', 'اری', 'آری']:

                    entry_3.pack_forget()
                    text_1.pack_forget()
                    app(copy_of_the_guide)

                else:

                    entry_3.destroy()
                    text_1.destroy()
                    original_text.config(text="پس خداحافظ")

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

                    original_text.config(text=f"عدد مورد نظر شما {result} می باشد", font=("Arial", 20), bg="#000011", pady=5)
                    text_1 = tk.Label(text="آیا می خواهید دوباره با برنامه کار کنید\nاگر می خواهید دوباره استفاده کنید بنویسید بلی",\
                    font=("Arial", 18), pady=5, bg="#000011")
                    text_1.pack()

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack(pady=5)
                    entry_3.bind("<Return>", diamond_2)

                else:

                    copy_of_the_guide = False
                    entry_2.pack_forget()

                    original_text.config(text=emojize("متاسفانه نمی تونم انجام بدم دوباره تلاش کنید\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"),\
                    font=("Arial", 20), bg="#000011", pady=5)

                    entry_3 = tk.Entry(width=60, bg="#222222")
                    entry_3.pack()
                    entry_3.bind("<Return>", diamond_3)
            elif len(text_2) != 2:

                copy_of_the_guide = False
                entry_2.pack_forget()

                original_text.config(text=emojize\
                ("متاسفانه تعداد متغیر ها با تعداد مورد نیاز همخوانی ندارد\nاگر شما می خواهید دوباره انجام دهید در بخش پایین :backhand_index_pointing_down: یک Enter بزنید"), pady=5)

                entry_3 = tk.Entry(width=60, bg="#222222")
                entry_3.pack()
                entry_3.bind("<Return>", diamond_3)

        if bool(re.search('مربع', entry_1.get())) == True or\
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

            original_text.config(text=emojize("خب عدد مورد نظرت رو وارد کن\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
            font=("Arial", 20), bg="#000011", pady=5)

            entry_2 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>" , square_1)

        elif bool(re.search('مستطیل', entry_1.get())) == True or\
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

            original_text.config(text=emojize("خب دو عدد مورد نظرت رو وارد کن (برای مثال: ۱۰,۲۰)\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
            font=("Arial", 20), bg="#000011", pady=5)

            entry_2 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", rectangle_1)

        elif bool(re.search('مثلث', entry_1.get())) == True or\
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

            original_text.config(text=emojize("خب دو عدد مورد نظرت رو وارد کن (برای مثال: ۱۰,۲۰)\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
            font=("Arial", 20), bg="#000011", pady=5)
            entry_2 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
            entry_2.pack(pady=5)

            entry_2.bind("<Return>", triangle_1)

        elif bool(re.search('دایره', entry_1.get())) == True or\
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

            original_text.config(text=emojize("خب می خواهی جوابت دقیق باشه یا تقریبی؟\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
            font=("Arial", 20), bg="#000011", pady=5)

            entry_2 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", circle)

        elif bool(re.search('ذوزنقه', entry_1.get())) == True or\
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

            original_text.config(text=emojize("خب سه عدد مورد نظرت رو وارد کن\n(برای مثال: ۲۰(قاعده ی بزرگ), ۱۵(قاعده ی کوچک), ۵(ارتفاع)\nطرز نوشتن: ۵,۱۵,۲۰ یا ۵,۲۰,۱۵)\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
            font=("Arial", 20), bg="#000011", pady=5)

            entry_2 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", trapezoid_1)

        elif bool(re.search('لوزی', entry_1.get())) == True or\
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

            original_text.config(text=emojize("خب دو عدد مورد نظرت رو وارد کن (برای مثال: ۱۰,۲۰)\nروی اینجا :backhand_index_pointing_down: کلیک کن"),\
            font=("Arial", 20), bg="#000011", pady=5)

            entry_2 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
            entry_2.pack(pady=5)
            entry_2.bind("<Return>", diamond_1)

    if copy_of_the_guide == True:

        original_text.config(text="سلام به برنامه خوش آمدید", font=("Arial", 20), bg="#000011", pady=10)

    elif copy_of_the_guide == False:

        original_text.config(text="خب شکل مورد نظرتون را وارد کنید", font=("Arial", 20), bg="#000011", pady=10)

    entry_1 = tk.Entry(main_image, font=("Arial", 15), bg="#222222", width=60)
    entry_1.pack(pady=5)
    entry_1.bind("<Return>", shapes)

    subtext = tk.Label(main_image, text="کدام شکل را می خواهید مساحتش را پیدا کنید", font=("Arial", 18), bg="#000011", fg="#AADDFF")
    subtext.pack(anchor="e", padx=20, pady=10)

    sub_text_1 = tk.Label(main_image, text="1. مربع", font=("Arial", 16), bg="#000011", fg="#AAFFFF")
    sub_text_1.pack(anchor="e", padx=20, pady=(0, 10))

    sub_text_2 = tk.Label(main_image, text="2. مستطیل", font=("Arial", 16), bg="#000011", fg="#AAFFFF")
    sub_text_2.pack(anchor="e", padx=20, pady=(0, 10))

    sub_text_3 = tk.Label(main_image, text="3. مثلث", font=("Arial", 16), bg="#000011", fg="#AAFFFF")
    sub_text_3.pack(anchor="e", padx=20, pady=(0, 10))

    sub_text_4 = tk.Label(main_image, text="4. دایره", font=("Arial", 16), bg="#000011", fg="#AAFFFF")
    sub_text_4.pack(anchor="e", padx=20, pady=(0, 10))

    sub_text_5 = tk.Label(main_image, text="5. ذوزنقه", font=("Arial", 16), bg="#000011", fg="#AAFFFF")
    sub_text_5.pack(anchor="e", padx=20, pady=(0, 10))

    sub_text_6 = tk.Label(main_image, text="6. لوزی", font=("Arial", 16), bg="#000011", fg="#AAFFFF")
    sub_text_6.pack(anchor="e", padx=20, pady=(0, 10))

app(guide)
main_image.mainloop()