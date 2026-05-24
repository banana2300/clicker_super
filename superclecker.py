import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
import random
import string
import time

# =====================
# зміни
# =====================

coins = 0
click_power = 1
rebirths = 0
pet_bonus = 0
multiplier = 1

auto_income = 0
upgrade_cost = 10
rebirth_cost = 100
auto_cost = 50

owned_pets = []

last_bonus_time = 0

# =====================
# пети
# =====================

pets = {
    "🐱 Floppa": (1000, 5),
    "😺 Garfield": (10000, 20),
    "🐉 Dragon": (100000, 100),
    "😈 Demon": (1000000, 500),
}

# =====================
# пороль
# =====================

def generate_password():
    return ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(6))

admin_password = generate_password()

# =====================
# сахраниние/загрузка
# =====================

def save_game():
    data = {
        "coins": coins,
        "click_power": click_power,
        "rebirths": rebirths,
        "pet_bonus": pet_bonus,
        "multiplier": multiplier,
        "auto_income": auto_income,
        "upgrade_cost": upgrade_cost,
        "rebirth_cost": rebirth_cost,
        "auto_cost": auto_cost,
        "owned_pets": owned_pets,
        "last_bonus_time": last_bonus_time
    }

    with open("save.json", "w") as f:
        json.dump(data, f)

def load_game():
    global coins, click_power, rebirths, pet_bonus
    global multiplier, auto_income
    global upgrade_cost, rebirth_cost, auto_cost
    global owned_pets, last_bonus_time

    if os.path.exists("save.json"):
        with open("save.json", "r") as f:
            data = json.load(f)

            coins = data.get("coins", 0)
            click_power = data.get("click_power", 1)
            rebirths = data.get("rebirths", 0)
            pet_bonus = data.get("pet_bonus", 0)
            multiplier = data.get("multiplier", 1)
            auto_income = data.get("auto_income", 0)
            upgrade_cost = data.get("upgrade_cost", 10)
            rebirth_cost = data.get("rebirth_cost", 100)
            auto_cost = data.get("auto_cost", 50)
            owned_pets = data.get("owned_pets", [])
            last_bonus_time = data.get("last_bonus_time", 0)

# =====================
# ui update
# =====================

def update_labels():
    coins_label.config(text=f"💰 Coins: {coins}")
    stats_label.config(
        text=f"Click {click_power} | Bonus {pet_bonus} | x{multiplier}"
    )
    rebirth_label.config(
        text=f"Rebirths: {rebirths} | Auto: {auto_income}/sec"
    )
    pets_label.config(text=" ".join(owned_pets))

# =====================
# игр функції
# =====================

def click():
    global coins
    gain = (click_power + pet_bonus) * multiplier
    coins += gain
    update_labels()

def auto_click():
    global coins
    coins += auto_income
    update_labels()
    root.after(1000, auto_click)

def upgrade():
    global coins, click_power, upgrade_cost
    if coins >= upgrade_cost:
        coins -= upgrade_cost
        click_power += 1
        upgrade_cost = int(upgrade_cost * 1.5)
    update_labels()

def buy_auto():
    global coins, auto_income, auto_cost
    if coins >= auto_cost:
        coins -= auto_cost
        auto_income += 1
        auto_cost = int(auto_cost * 1.7)
    update_labels()

def rebirth():
    global coins, click_power, rebirths
    global pet_bonus, multiplier
    global rebirth_cost, upgrade_cost

    if coins >= rebirth_cost:
        coins = 0
        click_power = 1
        upgrade_cost = 10
        rebirths += 1
        multiplier += 1
        pet_bonus += 2
        rebirth_cost *= 2

    update_labels()

def buy_pet(name):
    global coins, pet_bonus

    cost, bonus = pets[name]

    if coins >= cost:
        coins -= cost
        pet_bonus += bonus
        owned_pets.append(name.split()[0])

    update_labels()

# =====================
# дейлик
# =====================

def daily_bonus():
    global coins, last_bonus_time

    now = time.time()

    if now - last_bonus_time >= 86400:
        coins += 500
        last_bonus_time = now
        messagebox.showinfo("Bonus", "Ти отримав 500 монет!")

    else:
        messagebox.showinfo("Bonus", "Бонус ще не готовий!")

    update_labels()

# =====================
# адмінка
# =====================

def admin_panel():
    code = simpledialog.askstring("Admin", "Пароль:")

    if code == admin_password:
        coins_add()

def coins_add():
    global coins
    coins += 100000
    update_labels()

# =====================
# авто сейв
# =====================

def autosave():
    save_game()
    root.after(5000, autosave)

# =====================
# вікно
# =====================

root = tk.Tk()
root.title("super puper cliker")
root.geometry("430x700")
root.config(bg="#121212")

coins_label = tk.Label(root, fg="gold", bg="#202020", font=("Arial", 22))
coins_label.pack(pady=10)

stats_label = tk.Label(root, fg="white", bg="#202020")
stats_label.pack()

rebirth_label = tk.Label(root, fg="cyan", bg="#202020")
rebirth_label.pack()

pets_label = tk.Label(root, fg="lime", bg="#202020")
pets_label.pack(pady=5)

# кнопки

tk.Button(root, text=" натисни на цю кнопку ", font=("Arial", 18),
          command=click, bg="orange").pack(fill="x", pady=5)

tk.Button(root, text=f"⬆ абдейт",
          command=upgrade).pack(fill="x")

tk.Button(root, text=f"🤖 авто клік",
          command=buy_auto).pack(fill="x")

tk.Button(root, text=f"🌟 переродження",
          command=rebirth).pack(fill="x")

tk.Button(root, text="🎁 дейлик",
          command=daily_bonus).pack(fill="x")

for pet in pets:
    tk.Button(root, text=pet,
              command=lambda p=pet: buy_pet(p)).pack(fill="x")

tk.Button(root, text="💾 сохранение",
          command=save_game).pack(fill="x")

tk.Button(root, text="A",
          command=admin_panel, width=2).place(x=400, y=10)

# =====================

load_game()
update_labels()
auto_click()
autosave()

def close():
    save_game()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", close)

root.mainloop()








































































































































































































































