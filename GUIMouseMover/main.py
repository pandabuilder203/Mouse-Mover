import pyautogui as pag
import random, time, os, sys
import tkinter as tk
from tkinter import *
import datetime

# create and configure app window
root = tk.Tk()
#Get the current screen width and height
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

print("Screen width:", screen_width)
print("Screen height:", screen_height)
screen_width = screen_width / 4
screen_height = screen_height / 4
#Print the screen size
screen_width = int(screen_width)
screen_height = int(screen_height)
geo_set = str(f'{screen_width}x{screen_height}')

# configure frame
root.title("Mouse Mover")
root.geometry(geo_set)
root.rowconfigure((0, 1, 2, 3), weight=1)
root.columnconfigure((0, 1, 2, 3), weight=1)
root.configure(background="gray80")
root.resizable(True, True)

# set defaults
timers = ['Seconds', 'Minutes', 'Hours']
sec_timer = 0
min_timer = 0
hour_timer = 0
total_time = str(datetime.timedelta())
count = 0
tt = 'Time'
# help text
help_text = """
Helpful Information:

Use the sliders to set a timer in seconds, minutes, and hours.

Press start when you're ready to walk away from your machine. 

Quickly move the mouse into a corner of the screen to stop auto movement.

The mouse will move to random places on screen to keep the display active.

The app only works on the primary monitor.

The mouse will not click anything on the screen. 

** Does not currently run in replit. pyautogui commented out at top.

"""

about_text = """
	Built by elilearnscode	

	Move your mouse on the screen while you're AFK	

"""
# font object
fontobj = ("Arial", 16, "normal")


# start func
def start_btn():
	global sec_timer, min_timer, hour_timer, total_time
	print('Start Function Called')
	sec_timer = sec_slide.get()
	min_timer = min_slide.get()
	hour_timer = hr_slide.get()
	total_time = total_time
	# calculate total time
	if sec_timer >= 0:
		total_time = sec_timer
	if min_timer >= 0:
		total_time = total_time + (min_timer * 60)
	if hour_timer >= 0:
		total_time = total_time + (hour_timer * 60 * 60)
	convert = str(datetime.timedelta(seconds=total_time))
	tm_var.set(convert)
	print(
	 f'Seconds: {sec_slide.get()}\tMinutes: {min_slide.get()}\tHours: {hr_slide.get()}\tTotal Seconds: {total_time}\tConvert Time: {convert}'
	)
	move_mouse(total_time)


# move mouse func
def move_mouse(timer):
	print('Move Mouse Function Called')
	global count
	for k in range(timer):
		x = random.randint(100, 1000)
		y = random.randint(100, 900)
		pag.moveTo(x, y, 0.75)
		time.sleep(0.25)
		# test
		convert = str(datetime.timedelta(seconds=(timer - k)))
		tm_var.set(convert)
		root.update()
		# test ^^
		print(f'Seconds: {timer - k}')
		print(f'Seconds 2: {convert}')
		count += 1
		if count >= 220000:
			print('ERROR: Time Over Limit')
			break
	tm_var.set(str(datetime.timedelta(seconds=(timer))))
	root.update()


# bind enter key to entry widget
def enter_key(event):
	print("enter key pressed")
	start_btn()


# update label widget
def lbl_update(val):
	global sec_timer, min_timer, hour_timer, total_time
	print('Label Update Called')
	sec_timer = sec_slide.get()
	min_timer = min_slide.get()
	hour_timer = hr_slide.get()
	total_time = total_time
	# calculate total time
	if sec_timer >= 0:
		total_time = sec_timer
	if min_timer >= 0:
		total_time = total_time + (min_timer * 60)
	if hour_timer >= 0:
		total_time = total_time + (hour_timer * 60 * 60)
	convert = str(datetime.timedelta(seconds=total_time))
	tm_var.set(convert)
	print(
	 f'Seconds: {sec_slide.get()}\tMinutes: {min_slide.get()}\tHours: {hr_slide.get()}\tTotal Seconds: {total_time}\tConvert Time: {convert}'
	)


# create new window for app
def help_window():
	# new window test
	new_win = Toplevel(root)
	new_win.title("Help")
	#new_win.geometry("480x320")
	info_panel = tk.Label(new_win, text=help_text,
	                      justify='center').grid(row=0, column=0)


# create new window for app
def about_window():
	# new window test
	new_win = Toplevel(root)
	new_win.title("About")
	#new_win.geometry("480x320")
	info_panel = tk.Label(new_win, text=about_text,
	                      justify='center').grid(row=1, column=0)


# dark mode
def dark_mode(mode):
	if dark.get() == True:
		sec_slide.configure(bg='gray10', fg='white')
		min_slide.configure(bg='gray10', fg='white')
		hr_slide.configure(bg='gray10', fg='white')
		start.configure(bg='gray30', fg='white')
		time_lbl.config(bg='gray20', fg='white')
		menubar.configure(bg='gray75')
	if dark.get() == False:
		sec_slide.configure(bg='palegreen1', fg='black')
		min_slide.configure(bg='palegreen1', fg='black')
		hr_slide.configure(bg='palegreen1', fg='black')
		start.configure(bg='gray80', fg='black')
		time_lbl.config(bg='gray80', fg='black')
		menubar.configure(bg='thistle2')


# start button
start = tk.Button(root, text="Start", command=start_btn)
start.bind('<Return>', enter_key)  # bind enter key
start.bind('<KP_Enter>', enter_key)  # bind numpad enter/return key
start.grid(row=3, column=0, rowspan=1, columnspan=2, sticky=NSEW)

# total time label
tm_var = IntVar()
tm_var.set(total_time)
time_lbl = tk.Label(root,
                    textvariable=tm_var,
                    justify="center",
                    bg="gray80",
                    font=fontobj)
time_lbl.grid(
 row=3,
 column=2,
 rowspan=2,
 columnspan=2,
 sticky=NSEW,
)

# seconds slider
sct = IntVar()
sct.set(sec_timer)
sec_slide = tk.Scale(root,
                     variable=sct,
                     from_=0,
                     to=60,
                     command=lbl_update,
                     label=timers[0],
                     orient=HORIZONTAL,
                     background="palegreen1",
                     font=fontobj)
sec_slide.grid(row=0, column=0, columnspan=4, sticky=NSEW, padx=2, pady=2)
sec_slide.bind("<Left>", lambda e: sec_slide.set(sec_slide.get() - 1))
sec_slide.bind("<Right>", lambda e: sec_slide.set(sec_slide.get() + 1))

# minutes slider
mnt = IntVar()
mnt.set(min_timer)
min_slide = tk.Scale(root,
                     variable=mnt,
                     from_=0,
                     to=60,
                     command=lbl_update,
                     label=timers[1],
                     orient=HORIZONTAL,
                     background="palegreen1",
                     font=fontobj)
min_slide.grid(row=1, column=0, columnspan=4, sticky=NSEW, padx=2, pady=2)
min_slide.bind("<Left>", lambda e: min_slide.set(min_slide.get() - 1))
min_slide.bind("<Right>", lambda e: min_slide.set(min_slide.get() + 1))

# hours slider
hrt = IntVar()
hrt.set(hour_timer)
hr_slide = tk.Scale(root,
                    variable=hrt,
                    from_=0,
                    to=60,
                    command=lbl_update,
                    label=timers[2],
                    orient=HORIZONTAL,
                    background="palegreen1",
                    font=fontobj)
hr_slide.grid(row=2, column=0, columnspan=4, sticky=NSEW, padx=2, pady=2)
hr_slide.bind("<Left>", lambda e: hr_slide.set(hr_slide.get() - 1))
hr_slide.bind("<Right>", lambda e: hr_slide.set(hr_slide.get() + 1))

# create menubar area
menubar = tk.Menu(root, background="thistle2")

# Fill color One Picker
options = tk.Menu(menubar, tearoff=0, font=fontobj)
menubar.add_cascade(label='Options', menu=options)

# dark mode
dark = BooleanVar()
dark.set(False)
options.add_checkbutton(label="Dark Mode",
                        onvalue=True,
                        offvalue=False,
                        variable=dark,
                        command=lambda: dark_mode(dark.get()))

# Help Menu
help_ = tk.Menu(menubar, tearoff=0, font=fontobj)
menubar.add_cascade(label='Help', menu=help_)
help_.add_command(label='About', command=about_window)
help_.add_command(label='Help', command=help_window)
help_.add_command(label='Exit', command=root.destroy)

# add menubar to top
root.config(menu=menubar)

tk.mainloop()
