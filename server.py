from flask import Flask, render_template
import os

# Инициализация Flask
app = Flask(__name__)

# Главная страница
@app.route('/')
def index():
    return render_template('index.html', active_page='index')

# Страница героев
@app.route('/heroes')
def heroes():
    return render_template('heroes.html', active_page='heroes')

# Карта и элементы игры
@app.route('/map')
def game_map():
    return render_template('map.html', active_page='map')

# Глоссарий
@app.route('/glossary')
def glossary():
    return render_template('glossary.html', active_page='glossary')

# Об авторе
@app.route('/about')
def about():
    return render_template('about.html', active_page='about')

# Запуск приложения
if __name__ == '__main__':
    # Запускаем сервер
    app.run(debug=True, host='0.0.0.0', port=5000)
