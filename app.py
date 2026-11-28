from flask import Flask, request, redirect

app = Flask(__name__)

def load_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []

@app.route("/")
def home():
    tasks = load_tasks()
    
    tasks_html = ""
    if not tasks:
        tasks_html = "<p style='text-align: center; font-style: italic; color: #888;'>Ваш список пока пуст...</p>"
    else:
        tasks_html = "<ul class='task-list'>"
        for i, task in enumerate(tasks):
            tasks_html += f'''
            <li class="task-item">
                <span class="task-text">{task}</span> 
                <a href="/delete/{i}" class="delete-btn">Удалить</a>
            </li>'''
        tasks_html += "</ul>"

    # Возвращаем HTML с встроенными стилями (CSS)
    return f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Мой Планировщик</title>
        <!-- Подключаем шрифты с засечками из Google Fonts -->
        <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=Playfair+Display:ital,wght@0,400;1,400&display=swap" rel="stylesheet">
        
        <style>
            /* Базовые настройки */
            body {{
                background-color: #1a1a1a; /* Темный фон */
                color: #e0e0e0; /* Светлый текст */
                font-family: 'Cormorant Garamond', serif;
                margin: 0;
                padding: 40px 20px;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }}

            /* Главный контейнер с рамкой */
            .container {{
                max-width: 600px;
                width: 100%;
                padding: 50px;
                border: 1px solid #555;
                position: relative;
                background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%);
                box-shadow: 0 0 30px rgba(0,0,0,0.8);
            }}

            /* Декоративные уголки */
            .container::before, .container::after {{
                content: '';
                position: absolute;
                width: 20px;
                height: 20px;
                border: 1px solid #888;
            }}
            .container::before {{ top: -1px; left: -1px; border-right: none; border-bottom: none; }}
            .container::after {{ bottom: -1px; right: -1px; border-left: none; border-top: none; }}

            /* Заголовок */
            h1 {{
                font-family: 'Playfair Display', serif;
                font-size: 3rem;
                text-align: center;
                text-transform: uppercase;
                letter-spacing: 5px;
                margin-top: 0;
                color: #fff;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
            }}

            .subtitle {{
                text-align: center;
                font-size: 1.2rem;
                color: #aaa;
                margin-bottom: 40px;
                font-style: italic;
                letter-spacing: 1px;
            }}

            /* Форма добавления */
            .form-container {{
                display: flex;
                border-bottom: 1px solid #666;
                padding-bottom: 20px;
                margin-bottom: 30px;
            }}

            input[type="text"] {{
                flex-grow: 1;
                background: transparent;
                border: none;
                border-bottom: 1px solid #888;
                color: #fff;
                font-size: 1.2rem;
                font-family: 'Cormorant Garamond', serif;
                padding: 10px;
                outline: none;
                transition: border-color 0.3s;
            }}
            input[type="text"]::placeholder {{ color: #666; }}
18:19


input[type="text"]:focus {{ border-bottom-color: #fff; }}

            /* Кнопка добавить */
            button[type="submit"] {{
                background-color: #333;
                color: #fff;
                border: 1px solid #888;
                padding: 10px 20px;
                margin-left: 15px;
                font-family: 'Cormorant Garamond', serif;
                font-size: 1.1rem;
                text-transform: uppercase;
                letter-spacing: 2px;
                cursor: pointer;
                transition: all 0.3s;
            }}
            button[type="submit"]:hover {{
                background-color: #fff;
                color: #000;
            }}

            /* Список задач */
            .task-list {{
                list-style-type: none;
                padding: 0;
                margin: 0;
            }}

            .task-item {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 15px 0;
                border-bottom: 1px dashed #444;
                font-size: 1.3rem;
            }}

            .task-text {{ letter-spacing: 1px; }}

            /* Кнопка удалить */
            .delete-btn {{
                color: #888;
                text-decoration: none;
                font-family: sans-serif;
                font-size: 0.9rem;
                border: 1px solid #444;
                padding: 4px 10px;
                transition: all 0.3s;
            }}
            .delete-btn:hover {{
                color: #ff4a4a;
                border-color: #ff4a4a;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Мой Список Дел</h1>
            <div class="subtitle">Планировщик задач в стиле классицизма</div>
            
            <div class="form-container">
                <form action="/add" method="POST" style="display: flex; width: 100%;">
                    <input type="text" name="task" placeholder="Введите новую задачу..." required>
                    <button type="submit">Добавить</button>
                </form>
            </div>

            {tasks_html}
        </div>
    </body>
    </html>
    """

@app.route("/add", methods=["POST"])
def add_task():
    new_task = request.form.get("task")
    if new_task:
        with open("tasks.txt", "a", encoding="utf-8") as file:
            file.write(new_task + "\n")
    return redirect("/")

@app.route("/delete/<int:task_index>")
def delete_task(task_index):
    tasks = load_tasks()
    if 0 <= task_index < len(tasks):
        tasks.pop(task_index)
        with open("tasks.txt", "w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task + "\n")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)