# 🚗 Parkeos

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-2.3-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blueviolet)
![License](https://img.shields.io/badge/License-MIT-yellow)

Repositorio del proyecto **Parkeos**, un sistema de gestión de parqueos desarrollado con **Python**, **Flask** y **PostgreSQL**.

---

## 📥 Clonar el repositorio

Para clonar el proyecto en tu máquina local:

```bash
git clone https://github.com/IkalNaran/Parkeos.git
```

---

## ⚙️ Configuración de Git (solo la primera vez)

```bash
git config --global user.name "tu-nombre"
git config --global user.email "tucorreo@github.com"
```

---

## 🐍 Configuración del entorno virtual

### Crear el entorno virtual

```bash
python -m venv .venv
```

### Activar el entorno virtual

* **Windows**

```bash
env\Scripts\activate
```

* **Linux/macOS**

```bash
source env/bin/activate
```

> Aparecerá `(env)` al inicio de tu terminal indicando que el entorno está activo.

### Desactivar el entorno virtual

```bash
deactivate
```

---

## 📦 Instalación de dependencias

Instala los paquetes necesarios para el proyecto:

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuración del archivo `.env`

Crea un archivo `.env` en la raíz del proyecto con tus credenciales locales y configuración de la base de datos:

```env
SECRET_KEY=supersecreto
DATABASE_URL=postgresql://usuario:constraseña@localhost/nombredetubasededatos
FLASK_ENV=development
```

---

## 🚀 Ejecutar la aplicación

Para visualizar tu proyecto en tiempo real:

```bash
flask --app app.py run
```

---

## 📝 Uso de Git

Para tener los cambios de los demas:

```bash
git pull origin nombre-de-la-rama
```

---

Para cambiar y/o crear rama propia:

```bash
git branch tuname
```

Para subir cambios a tu rama:

```bash
git pull origin nombre-de-la-rama
```

Para subir cambios a tu rama:

---

## 📅 Cronograma de actividades

Consulta el cronograma del proyecto [aquí](https://docs.google.com/spreadsheets/d/1IvHZqNYwg1wTX57ZMJWUckWBgPMqwsTM/edit?usp=sharing&ouid=116829318687098602758&rtpof=true&sd=true).

---

## 📚 Tecnologías utilizadas

* **Python 3.12**
* **Flask 2.3**
* **PostgreSQL 15**
* **SQLAlchemy**
* **Jinja2**
* **HTML, CSS, JavaScript**

---

## ⚖️ Licencia

Este proyecto está bajo la licencia **QUE TE IMPORTA**.
