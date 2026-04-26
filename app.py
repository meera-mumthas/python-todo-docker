from flask import Flask, request, redirect, url_for

app = Flask(__name__)

# Each task = { "text": "...", "done": False }
tasks = []

@app.route('/')
def home():
    return f'''
    <html>
    <head>
        <title>To-Do App</title>
        <style>
            body {{
                font-family: Arial;
                background: linear-gradient(to right, #74ebd5, #ACB6E5);
                text-align: center;
                margin-top: 50px;
            }}
            .container {{
                background: white;
                padding: 20px;
                border-radius: 10px;
                width: 350px;
                margin: auto;
                box-shadow: 0 0 10px rgba(0,0,0,0.2);
            }}
            input[type="text"] {{
                width: 65%;
                padding: 8px;
            }}
            input[type="submit"] {{
                padding: 8px;
                background: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
            }}
            ul {{
                list-style: none;
                padding: 0;
            }}
            li {{
                margin: 10px 0;
                padding: 8px;
                border-radius: 5px;
                background: #f2f2f2;
            }}
            .done {{
                text-decoration: line-through;
                color: gray;
            }}
            a {{
                margin-left: 10px;
                text-decoration: none;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>✨ My To-Do List</h2>

            <form action="/add" method="post">
                <input type="text" name="task" placeholder="Enter task">
                <input type="submit" value="Add">
            </form>

            <ul>
                {''.join([
                    f"<li class={'done' if t['done'] else ''}>"
                    f"{t['text']}"
                    f"<a href='/toggle/{i}'>✔</a>"
                    f"<a href='/delete/{i}'>❌</a>"
                    f"</li>"
                    for i, t in enumerate(tasks)
                ])}
            </ul>
        </div>
    </body>
    </html>
    '''

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append({"text": task, "done": False})
    return redirect(url_for('home'))

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for('home'))

@app.route('/toggle/<int:index>')
def toggle(index):
    if 0 <= index < len(tasks):
        tasks[index]['done'] = not tasks[index]['done']
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)