# 📊 Calculadora de Costos y Ganancias para Dropi

Una calculadora web hecha con **Flask** para vendedores de **Dropi**, que permite calcular:

- Precio mínimo de venta (para no perder).
- Precio recomendado según el margen deseado.
- Ganancia neta por unidad (si ingresas un precio de venta manual).

## 🚀 Instalación local

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/TU-USUARIO/calculadora-dropi.git
   cd calculadora-dropi
   ```

2. Crear entorno virtual e instalar dependencias:
   ```bash
   python -m venv venv
   source venv/bin/activate   # En Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Ejecutar la app:
   ```bash
   python app.py
   ```
   👉 Abre en tu navegador: [http://localhost:5000](http://localhost:5000)

## 🌐 Deploy en Render

1. Subir este proyecto a **GitHub**.  
2. Crear un nuevo servicio en Render.  
3. Configuración:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
4. ¡Listo! Render te dará una URL pública.
