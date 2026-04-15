# Repositorio académico XML – Solución de referencia

Esta solución implementa una aplicación web en **Python + Flask** que:

- carga una colección de documentos XML;
- valida cada documento contra un esquema XSD;
- ejecuta consultas XPath integradas;
- presenta resultados en una interfaz web sencilla;
- está preparada para subirse a GitHub y desplegarse en una plataforma pública.

## Estructura del proyecto

```text
lab_xml_web_solucion/
├── app.py
├── xml_repository.py
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   ├── xsd/
│   │   └── repositorio_academico.xsd
│   └── xml/
│       ├── doc001.xml
│       ├── doc002.xml
│       ├── ...
│       └── doc009.xml
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── documentos.html
│   ├── documento.html
│   ├── consultas.html
│   └── error.html
└── static/
    └── styles.css
```

## Requisitos

- Python 3.10 o superior
- Git
- Cuenta en GitHub
- Plataforma de despliegue público compatible con aplicaciones Python

## Ejecución local

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### Linux / macOS / WSL

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

## ¿Qué puede validar el docente?

1. El listado general de documentos.
2. El detalle de cada documento.
3. Las consultas predefinidas.
4. Una consulta XPath libre sobre la colección.
5. Que los XML son válidos frente al XSD, ya que la app falla si hay documentos inválidos.

## Despliegue recomendado

1. Crear un repositorio en GitHub.
2. Subir todos los archivos del proyecto.
3. Crear un servicio web en la plataforma elegida.
4. Configurar:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
5. Verificar la URL pública.

## Consultas de prueba sugeridas

- Publicados después de 2022
- Autor: `Ana Torres`
- Palabra clave: `XML`
- Metadatos por tipo: `articulo_revista`
- XPath libre: `//titulo/text()`
- XPath libre: `count(//documento)`

## Posibles mejoras

- Reemplazar el almacenamiento en archivos por una base de datos XML nativa como BaseX.
- Añadir autenticación.
- Permitir carga de nuevos documentos desde la interfaz.
- Incorporar XQuery además de XPath.
