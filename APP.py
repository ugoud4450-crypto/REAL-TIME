import tkinter as tk
import time
import threading
import winsound  # for alarm sound (Windows only)

def update_time():
    """Update the clock every second"""
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    root.after(1000, update_time)

def set_alarm():
    """Set alarm time from user input"""
    alarm_time = alarm_entry.get()
    if alarm_time:
        status_label.config(text=f"Alarm set for {alarm_time}")
        threading.Thread(target=check_alarm, args=(alarm_time,), daemon=True).start()

def check_alarm(alarm_time):
    """Check if current time matches alarm time"""
    while True:
        current_time = time.strftime("%H:%M:%S")
        if current_time == alarm_time:
            status_label.config(text="Alarm ringing!")
            # Play a beep sound for 5 seconds
            for i in range(5):
                winsound.Beep(1000, 500)  # frequency=1000Hz, duration=500ms
            break
        time.sleep(1)

# GUI setup
root = tk.Tk()
root.title("Real-Time Clock & Alarm")

clock_label = tk.Label(root, font=("Arial", 40), fg="blue")
clock_label.pack(pady=20)

alarm_entry = tk.Entry(root, font=("Arial", 20))
alarm_entry.pack(pady=10)
alarm_entry.insert(0, "HH:MM:SS")  # placeholder

set_button = tk.Button(root, text="Set Alarm", command=set_alarm, font=("Arial", 15))
set_button.pack(pady=10)

status_label = tk.Label(root, text="", font=("Arial", 15), fg="red")
status_label.pack(pady=10)

update_time()
root.mainloop()