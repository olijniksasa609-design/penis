import sys
import tkinter as tk
import keyboard

def exit_program():
    # Знімаємо блокування перед виходом
    keyboard.unhook_all()
    root.destroy()
    sys.exit()

# Створюємо головне вікно
root = tk.Tk()
root.attributes("-fullscreen", True)
root.configure(background="black")

# Блокуємо системні клавіші та комбінації (Alt+F4, Windows-клавішу тощо)
# Блокуємо саму клавішу F4, щоб Alt+F4 не спрацювало
keyboard.block_key('f4')
# Блокуємо клавішу Windows, щоб користувач не міг вийти в меню Пуск
keyboard.block_key('windows')

# Вихід із програми лише за комбінацією клавіш, наприклад, Ctrl + Shift + Esc (або інша комбінація)
keyboard.add_hotkey('ctrl+shift+esc', exit_program)

# На всякий випадок відключаємо закриття вікна хрестиком
root.protocol("WM_DELETE_WINDOW", lambda: None)

root.mainloop()