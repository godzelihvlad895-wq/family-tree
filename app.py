from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_me_123'

DATABASE = 'family_web.db'

# ============================================
# БАЗА ДАННЫХ
# ============================================

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS trees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        login TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )''')
    conn.execute('''CREATE TABLE IF NOT EXISTS people (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tree_id INTEGER NOT NULL,
        name TEXT NOT NULL,
        birth_date TEXT,
        gender TEXT
    )''')
    conn.execute('''CREATE TABLE IF NOT EXISTS relationships (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tree_id INTEGER NOT NULL,
        parent_id INTEGER,
        child_id INTEGER
    )''')
    conn.commit()
    conn.close()

init_db()

# ============================================
# ЗАЩИТА (только для залогиненных)
# ============================================

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'tree_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

# ============================================
# МАРШРУТЫ
# ============================================

@app.route('/')
def index():
    if 'tree_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login_ = request.form['login']
        password = request.form['password']
        
        conn = get_db()
        tree = conn.execute('SELECT * FROM trees WHERE login = ?', (login_,)).fetchone()
        conn.close()
        
        if tree and check_password_hash(tree['password'], password):
            session['tree_id'] = tree['id']
            session['tree_name'] = tree['name']
            return redirect(url_for('dashboard'))
        else:
            flash('❌ Неверный логин или пароль')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        login_ = request.form['login']
        password = request.form['password']
        
        conn = get_db()
        try:
            cursor = conn.execute(
                'INSERT INTO trees (name, login, password) VALUES (?, ?, ?)',
                (name, login_, generate_password_hash(password))
            )
            conn.commit()
            session['tree_id'] = cursor.lastrowid
            session['tree_name'] = name
            conn.close()
            return redirect(url_for('dashboard'))
        except sqlite3.IntegrityError:
            conn.close()
            flash('❌ Такой логин уже занят')
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db()
    people_count = conn.execute(
        'SELECT COUNT(*) as c FROM people WHERE tree_id = ?', 
        (session['tree_id'],)
    ).fetchone()['c']
    rel_count = conn.execute(
        'SELECT COUNT(*) as c FROM relationships WHERE tree_id = ?', 
        (session['tree_id'],)
    ).fetchone()['c']
    conn.close()
    return render_template('dashboard.html', people_count=people_count, rel_count=rel_count)

@app.route('/people')
@login_required
def people():
    conn = get_db()
    all_people = conn.execute(
        'SELECT * FROM people WHERE tree_id = ? ORDER BY name', 
        (session['tree_id'],)
    ).fetchall()
    conn.close()
    return render_template('people.html', people=all_people)

@app.route('/people/add', methods=['GET', 'POST'])
@login_required
def add_person():
    if request.method == 'POST':
        name = request.form['name'].strip()
        birth_date = request.form.get('birth_date', '').strip()
        gender = request.form.get('gender', '').strip()
        parent_id = request.form.get('parent_id', '').strip()
        
        # Валидация
        if not name:
            flash('❌ Имя обязательно!')
            return redirect(url_for('add_person'))
        
        conn = get_db()
        cursor = conn.execute(
            'INSERT INTO people (tree_id, name, birth_date, gender) VALUES (?, ?, ?, ?)',
            (session['tree_id'], name, birth_date if birth_date else None, gender if gender else None)
        )
        new_person_id = cursor.lastrowid
        
        # Если выбран родитель — создаем связь
        if parent_id:
            conn.execute(
                'INSERT INTO relationships (tree_id, parent_id, child_id) VALUES (?, ?, ?)',
                (session['tree_id'], int(parent_id), new_person_id)
            )
        
        conn.commit()
        conn.close()
        flash(f'✅ {name} добавлен в дерево!')
        return redirect(url_for('people'))
    
    # GET — показываем форму со списком людей для выбора родителя
    conn = get_db()
    all_people = conn.execute(
        'SELECT * FROM people WHERE tree_id = ? ORDER BY name',
        (session['tree_id'],)
    ).fetchall()
    conn.close()
    
    return render_template('add_person.html', people=all_people)

@app.route('/people/edit/<int:person_id>', methods=['GET', 'POST'])
@login_required
def edit_person(person_id):
    conn = get_db()
    
    # Проверяем, что человек принадлежит этому дереву
    person = conn.execute(
        'SELECT * FROM people WHERE id = ? AND tree_id = ?',
        (person_id, session['tree_id'])
    ).fetchone()
    
    if not person:
        conn.close()
        flash('❌ Человек не найден')
        return redirect(url_for('people'))
    
    # Получаем текущего родителя (если есть)
    current_parent = conn.execute(
        'SELECT parent_id FROM relationships WHERE child_id = ? AND tree_id = ?',
        (person_id, session['tree_id'])
    ).fetchone()
    current_parent_id = current_parent['parent_id'] if current_parent else None
    
    if request.method == 'POST':
        name = request.form['name'].strip()
        birth_date = request.form.get('birth_date', '').strip()
        gender = request.form.get('gender', '').strip()
        parent_id = request.form.get('parent_id', '').strip()
        
        if not name:
            conn.close()
            flash('❌ Имя обязательно!')
            return redirect(url_for('edit_person', person_id=person_id))
        
        # Обновляем данные человека
        conn.execute(
            'UPDATE people SET name = ?, birth_date = ?, gender = ? WHERE id = ? AND tree_id = ?',
            (name, birth_date if birth_date else None, gender if gender else None, person_id, session['tree_id'])
        )
        
        # Удаляем старую связь с родителем
        conn.execute(
            'DELETE FROM relationships WHERE child_id = ? AND tree_id = ?',
            (person_id, session['tree_id'])
        )
        
        # Если выбран новый родитель — создаем новую связь
        if parent_id:
            conn.execute(
                'INSERT INTO relationships (tree_id, parent_id, child_id) VALUES (?, ?, ?)',
                (session['tree_id'], int(parent_id), person_id)
            )
        
        conn.commit()
        conn.close()
        flash(f'✅ {name} обновлен!')
        return redirect(url_for('people'))
    
    # GET — показываем форму с текущими данными
    all_people = conn.execute(
        'SELECT * FROM people WHERE tree_id = ? AND id != ? ORDER BY name',
        (session['tree_id'], person_id)
    ).fetchall()
    conn.close()
    
    return render_template('edit_person.html', person=person, people=all_people, current_parent_id=current_parent_id)

@app.route('/people/delete/<int:person_id>')
@login_required
def delete_person(person_id):
    conn = get_db()
    # Проверка, что человек принадлежит этому дереву
    person = conn.execute(
        'SELECT * FROM people WHERE id = ? AND tree_id = ?',
        (person_id, session['tree_id'])
    ).fetchone()
    
    if person:
        # Удаляем все связи (где он родитель или ребенок)
        conn.execute('DELETE FROM relationships WHERE parent_id = ? OR child_id = ?', 
                     (person_id, person_id))
        # Удаляем самого человека
        conn.execute('DELETE FROM people WHERE id = ?', (person_id,))
        conn.commit()
        flash(f'✅ {person["name"]} удален')
    else:
        flash('❌ Человек не найден')
    
    conn.close()
    return redirect(url_for('people'))

@app.route('/tree')
@login_required
def tree():
    conn = get_db()
    people_rows = conn.execute(
        'SELECT * FROM people WHERE tree_id = ?', 
        (session['tree_id'],)
    ).fetchall()
    rel_rows = conn.execute(
        'SELECT parent_id, child_id FROM relationships WHERE tree_id = ?', 
        (session['tree_id'],)
    ).fetchall()
    conn.close()
    
    people_dict = {p['id']: dict(p) for p in people_rows}
    relationships = [(r['parent_id'], r['child_id']) for r in rel_rows]
    
    # Ищем корни (те, у кого нет родителей)
    all_children = set(c for _, c in relationships)
    roots = [pid for pid in people_dict if pid not in all_children]
    
    # Рекурсивно строим узел + считаем потомков и глубину
    def build_node(pid):
        node = dict(people_dict[pid])
        children = [build_node(c) for p, c in relationships if p == pid]
        node['children'] = children
        
        # Сколько всего потомков (прямых + косвенных)
        def count_desc(node):
            total = len(node['children'])
            for ch in node['children']:
                total += count_desc(ch)
            return total
        node['descendants_count'] = count_desc(node)
        
        # Глубина поддерева от этого узла
        def calc_depth(node):
            if not node['children']:
                return 1
            return 1 + max(calc_depth(ch) for ch in node['children'])
        node['depth'] = calc_depth(node)
        
        return node
    
    tree_data = [build_node(r) for r in roots]
    
    # Общая статистика для красивых счётчиков
    total_people = len(people_dict)
    total_branches = len(tree_data)              # кол-во корней (веток)
    max_depth = max((n['depth'] for n in tree_data), default=0)  # макс. глубина
    
    return render_template(
        'tree.html', 
        tree=tree_data,
        total_people=total_people,
        total_branches=total_branches,
        max_depth=max_depth
    )

    # Строим дерево как вложенную структуру
    def build_node(pid):
        node = dict(people_dict[pid])
        node['children'] = [build_node(c) for p, c in relationships if p == pid]
        return node
    
    tree_data = [build_node(r) for r in roots]
    return render_template('tree.html', tree=tree_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)