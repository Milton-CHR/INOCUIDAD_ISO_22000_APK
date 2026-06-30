# InocuidadApp

Aplicación móvil desarrollada en Python y Kivy para registrar inspecciones de inocuidad alimentaria en kioscos universitarios.

## Características

- Registro de inspecciones.
- Evaluación de higiene.
- Evaluación de manipulación.
- Evaluación de conservación.
- Observaciones.
- Envío de datos a Supabase mediante API REST.

## Tecnologías

- Python 3.11
- Kivy 2.3
- SQLite
- Supabase
- Requests
- Buildozer

## Estructura

```
app/
│
├── controllers/
├── models/
├── services/
├── views/
├── widgets/
├── assets/
├── main.py
└── buildozer.spec
```

## Instalación

Clonar el repositorio

```bash
git clone https://github.com/usuario/inocuidad_app.git
```

Crear entorno virtual

```bash
python3 -m venv venv
```

Activarlo

Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Instalar dependencias

```bash
pip install -r requirements.txt
```

Ejecutar

```bash
python main.py
```

## Compilar APK

```bash
buildozer android debug
```

## Autor

Universidad Autónoma Gabriel René Moreno

Facultad de Ciencias de la Computación y Telecomunicaciones

Proyecto académico.