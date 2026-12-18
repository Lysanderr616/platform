
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE = "learning_progress.json"

lessons = {
    "HTML": {
        "text": "HTML — язык разметки веб-страниц.\n\n"
                "Он используется для создания структуры сайта.\n\n"
                "Основные теги:\n"
                "<html> — начало документа\n"
                "<h1> — заголовок\n"
                "<p> — абзац\n"
                "<img> — изображение\n"
                "<a> — ссылка\n\n"
                "Пример:\n<h1>Мой первый сайт</h1>\n<p>Привет, мир!</p>",
        "question": "Какой тег используется для заголовка?",
        "answer": "<h1>"
    },
    "CSS": {
        "text": "CSS — язык оформления веб-страниц.\n\n"
                "С помощью CSS можно менять цвета, размеры и расположение элементов.\n\n"
                "Основные свойства:\n"
                "color — цвет текста\n"
                "background — фон\n"
                "font-size — размер текста\n"
                "margin — внешний отступ\n\n"
                "Пример:\np { color: red; }",
        "question": "Какое свойство изменяет цвет текста?",
        "answer": "color"
    },
    "JavaScript": {
        "text": "JavaScript — язык программирования для сайтов.\n\n"
                "Он добавляет интерактивность и действия на странице.\n\n"
                "Основные команды:\n"
                "let — создание переменной\n"
                "const — постоянная переменная\n"
                "alert() — сообщение\n"
                "console.log() — вывод информации\n\n"
                "Пример:\nlet name = 'Alex';\nalert(name);",
        "question": "Какая команда выводит сообщение?",
        "answer": "alert()"
    },
    "Python": {
        "text": "Python — простой и популярный язык программирования.\n\n"
                "Он применяется для создания программ, сайтов и анализа данных.\n\n"
                "Основные команды:\n"
                "print() — вывод текста\n"
                "input() — ввод данных\n"
                "if — условие\n"
                "for — цикл\n\n"
                "Пример:\nprint('Привет, мир!')",
        "question": "Какая команда выводит текст в Python?",
        "answer": "print()"
    },
    "SQL": {
        "text": "SQL — язык работы с базами данных.\n\n"
                "Он позволяет добавлять, изменять и получать информацию.\n\n"
                "Основные команды:\n"
                "SELECT — получение данных\n"
                "INSERT — добавление\n"
                "UPDATE — изменение\n"
                "DELETE — удаление\n\n"
                "Пример:\nSELECT * FROM users;",
        "question": "Какая команда получает данные?",
        "answer": "SELECT"
    },
    "Git": {
        "text": "Git — система контроля версий.\n\n"
                "Она помогает сохранять изменения проекта и работать в команде.\n\n"
                "Основные команды:\n"
                "git init — создание репозитория\n"
                "git add — добавление файлов\n"
                "git commit — сохранение изменений\n"
                "git push — отправка изменений\n\n"
                "Пример:\ngit add .\ngit commit -m 'First commit'",
        "question": "Какая команда сохраняет изменения?",
        "answer": "git commit"
    },
    "C++": {
        "text": "C++ — язык программирования общего назначения.\n\n"
                "Он используется для создания игр, программ и систем.\n\n"
                "Основные элементы:\n"
                "int — целое число\n"
                "string — строка\n"
                "cout — вывод информации\n"
                "cin — ввод информации\n\n"
                "Пример:\n#include <iostream>\nusing namespace std;\nint main() {\n    cout << \"Hello!\";\n}",
        "question": "Какой оператор выводит текст в C++?",
        "answer": "cout"
    }
}

if os.path.exists(FILE):
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            progress = json.load(f)
    except:
        progress = []
else:
    progress = []

root = tk.Tk()
root.title("КОД ДЛЯ ВСЕХ | Обучение программированию")
root.geometry("1150x730")
root.minsize(900, 600)
root.configure(bg="#111827")

BG = "#111827"
PANEL = "#1e293b"
PURPLE = "#7c5cff"
WHITE = "#f8fafc"
GRAY = "#94a3b8"
GREEN = "#22c55e"

font_size = 12
high_contrast = False
focus_mode = False
current_lesson = None

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background=PANEL,
    foreground=WHITE,
    fieldbackground=PANEL,
    rowheight=30
)

def save_progress():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(progress, f, ensure_ascii=False, indent=4)

def change_font(value):
    global font_size
    font_size = max(10, min(24, font_size + value))
    show_lesson(current_lesson)

def toggle_contrast():
    global high_contrast
    high_contrast = not high_contrast

    if high_contrast:
        root.configure(bg="black")
        content.configure(bg="black")
        lesson_text.configure(bg="black", fg="yellow",
                              insertbackground="white")
    else:
        root.configure(bg=BG)
        content.configure(bg=BG)
        lesson_text.configure(bg=PANEL, fg=WHITE,
                              insertbackground=WHITE)

def toggle_focus():
    global focus_mode
    focus_mode = not focus_mode

    if focus_mode:
        sidebar.pack_forget()
        header.pack_forget()
        focus_btn.config(text="Выйти из фокуса")
    else:
        sidebar.pack(side="left", fill="y")
        header.pack(fill="x")
        focus_btn.config(text="Режим фокуса")

def speak():
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(lesson_text.get("1.0", "end"))
        engine.runAndWait()
    except ImportError:
        messagebox.showinfo(
            "Озвучивание",
            "Для озвучивания установите библиотеку:\npip install pyttsx3"
        )
    except Exception as e:
        messagebox.showerror("Ошибка озвучивания", str(e))

def show_lesson(name):
    global current_lesson
    current_lesson = name

    lesson = lessons[name]

    lesson_title.config(text=name)
    lesson_text.config(state="normal")
    lesson_text.delete("1.0", "end")
    lesson_text.insert("1.0", lesson["text"])
    lesson_text.config(font=("Arial", font_size),
                       state="disabled")

    question.config(text=lesson["question"])
    answer_entry.delete(0, "end")

    status = "Изучено" if name in progress else "Не изучено"
    lesson_status.config(text="Статус: " + status)

def select_lesson(name):
    show_lesson(name)

def check_answer():
    if not current_lesson:
        return

    correct = lessons[current_lesson]["answer"].lower()
    answer = answer_entry.get().strip().lower()

    if answer == correct:
        if current_lesson not in progress:
            progress.append(current_lesson)
            save_progress()

        lesson_status.config(text="Статус: Изучено ✓", fg=GREEN)
        update_progress()

        messagebox.showinfo("Правильно!", "Отличная работа! Ответ верный.")
    else:
        messagebox.showwarning(
            "Попробуйте ещё раз",
            "Ответ неправильный. Повторите материал урока."
        )

def update_progress():
    count = len(progress)
    total = len(lessons)
    percent = int(count / total * 100)

    progress_label.config(text=f"Прогресс обучения: {percent}%")
    progress_bar["value"] = percent
    completed_label.config(text=f"{count} / {total} уроков завершено")

def show_home():
    show_lesson("HTML")

def show_all():
    text = "\n".join(
        name + (" ✓" if name in progress else " — Не изучено")
        for name in lessons
    )
    messagebox.showinfo("Мои курсы", text)

# Боковая панель
sidebar = tk.Frame(root, bg="#0b1120", width=230)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="💻 КОД ДЛЯ ВСЕХ",
    bg="#0b1120",
    fg=WHITE,
    font=("Arial", 17, "bold")
).pack(pady=30)

tk.Label(
    sidebar,
    text="ОБУЧАЮЩИЕ КУРСЫ",
    bg="#0b1120",
    fg=GRAY,
    font=("Arial", 9, "bold")
).pack(anchor="w", padx=18, pady=10)

for name in lessons:
    tk.Button(
        sidebar,
        text="   " + name,
        command=lambda n=name: select_lesson(n),
        bg="#0b1120",
        fg=WHITE,
        activebackground=PURPLE,
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        font=("Arial", 12),
        padx=15,
        pady=11,
        cursor="hand2"
    ).pack(fill="x", padx=8, pady=2)

tk.Label(
    sidebar,
    text="Учиться может каждый!",
    bg="#0b1120",
    fg=GRAY,
    font=("Arial", 9)
).pack(side="bottom", pady=20)

# Основная область
content = tk.Frame(root, bg=BG, padx=25, pady=15)
content.pack(side="right", fill="both", expand=True)

header = tk.Frame(content, bg=BG)
header.pack(fill="x")

tk.Label(
    header,
    text="Платформа обучения",
    bg=BG,
    fg=WHITE,
    font=("Arial", 22, "bold")
).pack(side="left")

button_frame = tk.Frame(header, bg=BG)
button_frame.pack(side="right")

def small_button(text, command):
    return tk.Button(
        button_frame,
        text=text,
        command=command,
        bg=PANEL,
        fg=WHITE,
        activebackground=PURPLE,
        activeforeground=WHITE,
        relief="flat",
        padx=9,
        pady=7,
        cursor="hand2"
    )

small_button("A+", lambda: change_font(2)).pack(side="left", padx=3)
small_button("A-", lambda: change_font(-2)).pack(side="left", padx=3)
small_button("Контраст", toggle_contrast).pack(side="left", padx=3)

focus_btn = small_button("Режим фокуса", toggle_focus)
focus_btn.pack(side="left", padx=3)

# Прогресс
progress_frame = tk.Frame(content, bg=PANEL, padx=18, pady=14)
progress_frame.pack(fill="x", pady=20)

progress_label = tk.Label(
    progress_frame,
    text="Прогресс обучения: 0%",
    bg=PANEL,
    fg=WHITE,
    font=("Arial", 13, "bold")
)
progress_label.pack(anchor="w")

progress_bar = ttk.Progressbar(
    progress_frame,
    maximum=100,
    length=400
)
progress_bar.pack(fill="x", pady=10)

completed_label = tk.Label(
    progress_frame,
    text="0 / 7 уроков завершено",
    bg=PANEL,
    fg=GRAY
)
completed_label.pack(anchor="w")

# Название урока
lesson_title = tk.Label(
    content,
    text="HTML",
    bg=BG,
    fg=WHITE,
    font=("Arial", 21, "bold")
)
lesson_title.pack(anchor="w", pady=5)

lesson_status = tk.Label(
    content,
    text="Статус: Не изучено",
    bg=BG,
    fg=GRAY,
    font=("Arial", 10)
)
lesson_status.pack(anchor="w", pady=5)

# Материал урока
lesson_text = tk.Text(
    content,
    height=13,
    wrap="word",
    bg=PANEL,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    padx=18,
    pady=15,
    font=("Arial", font_size)
)
lesson_text.pack(fill="both", expand=True, pady=10)
lesson_text.config(state="disabled")

# Озвучивание
small_button("🔊 Озвучить урок", speak).pack(anchor="e", pady=5)

# Практическое задание
task_frame = tk.Frame(content, bg=PANEL, padx=18, pady=14)
task_frame.pack(fill="x", pady=10)

tk.Label(
    task_frame,
    text="ПРАКТИЧЕСКОЕ ЗАДАНИЕ",
    bg=PANEL,
    fg=PURPLE,
    font=("Arial", 11, "bold")
).pack(anchor="w")

question = tk.Label(
    task_frame,
    text="Какой тег используется для заголовка?",
    bg=PANEL,
    fg=WHITE,
    font=("Arial", 12)
)
question.pack(anchor="w", pady=10)

answer_entry = tk.Entry(
    task_frame,
    bg="#334155",
    fg=WHITE,
    insertbackground=WHITE,
    font=("Arial", 12),
    relief="flat"
)
answer_entry.pack(fill="x", ipady=8)

tk.Button(
    task_frame,
    text="Проверить ответ",
    command=check_answer,
    bg=PURPLE,
    fg=WHITE,
    activebackground="#6043d5",
    activeforeground=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    pady=10,
    cursor="hand2"
).pack(fill="x", pady=12)

# Управление клавиатурой
root.bind("<Control-plus>", lambda e: change_font(2))
root.bind("<Control-minus>", lambda e: change_font(-2))
root.bind("<Control-h>", lambda e: toggle_contrast())
root.bind("<Control-f>", lambda e: toggle_focus())
root.bind("<Return>", lambda e: check_answer())

update_progress()
show_lesson("HTML")

root.mainloop()
