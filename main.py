from flask import Flask, request, jsonify
import mysql.connector
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
PORT = 3000

# Configuração da conexão com o MySQL
db_config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'password',  # Troque pela sua senha
    'database': 'Filmezando'
}

# Servir arquivos estáticos da pasta public
app.static_folder = 'public'

# Rota para servir arquivos estáticos
@app.route('/<path:filename>')
def static_files(filename):
    return app.send_static_file(filename)

# Rota para servir uploads
@app.route('/uploads/<path:filename>')
def uploads_files(filename):
    from flask import send_from_directory
    return send_from_directory('public/uploads', filename)

# Rota para a página inicial
@app.route('/')
def index():
    return app.send_static_file('index.html')

# Rota para listar filmes
@app.route('/api/filmes', methods=['GET'])
def listar_filmes():
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM filmes')
        rows = cursor.fetchall()
        cursor.close()
        conexao.close()
        return jsonify(rows)
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para adicionar filme
@app.route('/api/filmes', methods=['POST'])
def adicionar_filme():
    titulo = request.form.get('titulo')
    genero = request.form.get('genero')
    ano = request.form.get('ano')
    capa = request.files.get('capa')
    capa_filename = None
    if capa:
        capa_filename = secure_filename(capa.filename)
        capa.save(os.path.join('public/uploads', capa_filename))
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        cursor.execute('INSERT INTO filmes (titulo, genero, ano, capa) VALUES (%s, %s, %s, %s)', (titulo, genero, ano, capa_filename))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Filme adicionado com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para editar filme
@app.route('/api/filmes/<int:id>', methods=['PUT'])
def editar_filme(id):
    titulo = request.form.get('titulo')
    genero = request.form.get('genero')
    ano = request.form.get('ano')
    capa = request.files.get('capa')
    capa_filename = None
    if capa:
        capa_filename = secure_filename(capa.filename)
        capa.save(os.path.join('public/uploads', capa_filename))
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        if capa_filename:
            cursor.execute('UPDATE filmes SET titulo=%s, genero=%s, ano=%s, capa=%s WHERE id=%s', (titulo, genero, ano, capa_filename, id))
        else:
            cursor.execute('UPDATE filmes SET titulo=%s, genero=%s, ano=%s WHERE id=%s', (titulo, genero, ano, id))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Filme editado com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para obter filme específico
@app.route('/api/filmes/<int:id>', methods=['GET'])
def obter_filme(id):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM filmes WHERE id=%s', (id,))
        row = cursor.fetchone()
        cursor.close()
        conexao.close()
        if row:
            return jsonify(row)
        else:
            return jsonify({'erro': 'Filme não encontrado'}), 404
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para excluir filme
@app.route('/api/filmes/<int:id>', methods=['DELETE'])
def excluir_filme(id):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        cursor.execute('DELETE FROM filmes WHERE id=%s', (id,))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Filme excluído com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para listar séries
@app.route('/api/series', methods=['GET'])
def listar_series():
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM series')
        rows = cursor.fetchall()
        cursor.close()
        conexao.close()
        return jsonify(rows)
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para adicionar série
@app.route('/api/series', methods=['POST'])
def adicionar_serie():
    titulo = request.form.get('titulo')
    genero = request.form.get('genero')
    ano = request.form.get('ano')
    capa = request.files.get('capa')
    capa_filename = None
    if capa:
        capa_filename = secure_filename(capa.filename)
        capa.save(os.path.join('public/uploads', capa_filename))
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        cursor.execute('INSERT INTO series (titulo, genero, ano, capa) VALUES (%s, %s, %s, %s)', (titulo, genero, ano, capa_filename))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Série adicionada com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para editar série
@app.route('/api/series/<int:id>', methods=['PUT'])
def editar_serie(id):
    titulo = request.form.get('titulo')
    genero = request.form.get('genero')
    ano = request.form.get('ano')
    capa = request.files.get('capa')
    capa_filename = None
    if capa:
        capa_filename = secure_filename(capa.filename)
        capa.save(os.path.join('public/uploads', capa_filename))
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        if capa_filename:
            cursor.execute('UPDATE series SET titulo=%s, genero=%s, ano=%s, capa=%s WHERE id=%s', (titulo, genero, ano, capa_filename, id))
        else:
            cursor.execute('UPDATE series SET titulo=%s, genero=%s, ano=%s WHERE id=%s', (titulo, genero, ano, id))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Série editada com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para obter série específica
@app.route('/api/series/<int:id>', methods=['GET'])
def obter_serie(id):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM series WHERE id=%s', (id,))
        row = cursor.fetchone()
        cursor.close()
        conexao.close()
        if row:
            return jsonify(row)
        else:
            return jsonify({'erro': 'Série não encontrada'}), 404
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para excluir série
@app.route('/api/series/<int:id>', methods=['DELETE'])
def excluir_serie(id):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        cursor.execute('DELETE FROM series WHERE id=%s', (id,))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Série excluída com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para listar desenhos
@app.route('/api/desenhos', methods=['GET'])
def listar_desenhos():
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM desenhos')
        rows = cursor.fetchall()
        cursor.close()
        conexao.close()
        return jsonify(rows)
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para adicionar desenho
@app.route('/api/desenhos', methods=['POST'])
def adicionar_desenho():
    titulo = request.form.get('titulo')
    genero = request.form.get('genero')
    ano = request.form.get('ano')
    capa = request.files.get('capa')
    capa_filename = None
    if capa:
        capa_filename = secure_filename(capa.filename)
        capa.save(os.path.join('public/uploads', capa_filename))
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        cursor.execute('INSERT INTO desenhos (titulo, genero, ano, capa) VALUES (%s, %s, %s, %s)', (titulo, genero, ano, capa_filename))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Desenho adicionado com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para editar desenho
@app.route('/api/desenhos/<int:id>', methods=['PUT'])
def editar_desenho(id):
    titulo = request.form.get('titulo')
    genero = request.form.get('genero')
    ano = request.form.get('ano')
    capa = request.files.get('capa')
    capa_filename = None
    if capa:
        capa_filename = secure_filename(capa.filename)
        capa.save(os.path.join('public/uploads', capa_filename))
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        if capa_filename:
            cursor.execute('UPDATE desenhos SET titulo=%s, genero=%s, ano=%s, capa=%s WHERE id=%s', (titulo, genero, ano, capa_filename, id))
        else:
            cursor.execute('UPDATE desenhos SET titulo=%s, genero=%s, ano=%s WHERE id=%s', (titulo, genero, ano, id))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Desenho editado com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para obter desenho específico
@app.route('/api/desenhos/<int:id>', methods=['GET'])
def obter_desenho(id):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM desenhos WHERE id=%s', (id,))
        row = cursor.fetchone()
        cursor.close()
        conexao.close()
        if row:
            return jsonify(row)
        else:
            return jsonify({'erro': 'Desenho não encontrado'}), 404
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

# Rota para excluir desenho
@app.route('/api/desenhos/<int:id>', methods=['DELETE'])
def excluir_desenho(id):
    try:
        conexao = mysql.connector.connect(**db_config)
        cursor = conexao.cursor()
        cursor.execute('DELETE FROM desenhos WHERE id=%s', (id,))
        conexao.commit()
        cursor.close()
        conexao.close()
        return jsonify({'mensagem': 'Desenho excluído com sucesso!'})
    except Exception as erro:
        return jsonify({'erro': str(erro)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=PORT)
