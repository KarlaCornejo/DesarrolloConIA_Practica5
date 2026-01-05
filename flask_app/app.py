"""
Aplicación Flask - Sistema de Gestión de Tareas
"""
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu-clave-secreta-aqui-cambiar-en-produccion'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# Modelo de base de datos
class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    completada = db.Column(db.Boolean, default=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'completada': self.completada,
            'fecha_creacion': self.fecha_creacion.isoformat()
        }


# Rutas
@app.route('/')
def index():
    """Página principal - Lista de tareas"""
    tareas = Tarea.query.order_by(Tarea.fecha_creacion.desc()).all()
    return render_template('index.html', tareas=tareas)


@app.route('/agregar', methods=['GET', 'POST'])
def agregar_tarea():
    """Agregar nueva tarea"""
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        descripcion = request.form.get('descripcion', '')
        
        if titulo:
            nueva_tarea = Tarea(titulo=titulo, descripcion=descripcion)
            db.session.add(nueva_tarea)
            db.session.commit()
            flash('Tarea agregada exitosamente!', 'success')
            return redirect(url_for('index'))
        else:
            flash('El título es requerido', 'error')
    
    return render_template('agregar.html')


@app.route('/tarea/<int:tarea_id>')
def ver_tarea(tarea_id):
    """Ver detalles de una tarea"""
    tarea = Tarea.query.get_or_404(tarea_id)
    return render_template('tarea.html', tarea=tarea)


@app.route('/tarea/<int:tarea_id>/editar', methods=['GET', 'POST'])
def editar_tarea(tarea_id):
    """Editar una tarea existente"""
    tarea = Tarea.query.get_or_404(tarea_id)
    
    if request.method == 'POST':
        tarea.titulo = request.form.get('titulo')
        tarea.descripcion = request.form.get('descripcion', '')
        db.session.commit()
        flash('Tarea actualizada exitosamente!', 'success')
        return redirect(url_for('ver_tarea', tarea_id=tarea.id))
    
    return render_template('editar.html', tarea=tarea)


@app.route('/tarea/<int:tarea_id>/completar', methods=['POST'])
def completar_tarea(tarea_id):
    """Marcar tarea como completada o no completada"""
    tarea = Tarea.query.get_or_404(tarea_id)
    tarea.completada = not tarea.completada
    db.session.commit()
    flash('Estado de tarea actualizado!', 'success')
    return redirect(url_for('index'))


@app.route('/tarea/<int:tarea_id>/eliminar', methods=['POST'])
def eliminar_tarea(tarea_id):
    """Eliminar una tarea"""
    tarea = Tarea.query.get_or_404(tarea_id)
    db.session.delete(tarea)
    db.session.commit()
    flash('Tarea eliminada exitosamente!', 'success')
    return redirect(url_for('index'))


# API REST
@app.route('/api/tareas', methods=['GET'])
def api_tareas():
    """API endpoint para obtener todas las tareas"""
    tareas = Tarea.query.all()
    return jsonify([tarea.to_dict() for tarea in tareas])


@app.route('/api/tarea/<int:tarea_id>', methods=['GET'])
def api_tarea(tarea_id):
    """API endpoint para obtener una tarea específica"""
    tarea = Tarea.query.get_or_404(tarea_id)
    return jsonify(tarea.to_dict())


@app.route('/api/tarea', methods=['POST'])
def api_crear_tarea():
    """API endpoint para crear una nueva tarea"""
    data = request.json
    nueva_tarea = Tarea(
        titulo=data.get('titulo'),
        descripcion=data.get('descripcion', '')
    )
    db.session.add(nueva_tarea)
    db.session.commit()
    return jsonify(nueva_tarea.to_dict()), 201


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
