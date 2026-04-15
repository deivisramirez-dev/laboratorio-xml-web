# Solución de referencia docente – Laboratorio 1 XML + Web

## 1. Propósito de esta solución

Este documento presenta una **solución de referencia completa** para que puedas:

1. probar el laboratorio antes de asignarlo;
2. validar el alcance técnico real de la actividad;
3. disponer de un proyecto base listo para publicar en GitHub;
4. contar con una aplicación web funcional que permita verificar consultas desde una URL pública.

> **Nota de alcance:** esta solución usa **Python + Flask + lxml** con una **colección de archivos XML validados contra un XSD**. Es una implementación docente viable, fácil de pilotar y muy útil para el laboratorio. Si después quieres, preparo una segunda versión apoyada en **BaseX** como base de datos XML nativa.

---

## 2. Arquitectura de la solución

### Stack utilizado

- **Backend:** Python + Flask
- **Procesamiento XML:** lxml
- **Validación:** XSD
- **Consultas:** XPath
- **Frontend:** HTML + CSS con plantillas Jinja2
- **Control de versiones:** GitHub
- **Despliegue sugerido:** servicio web público compatible con Python

### Qué hace la aplicación

La aplicación:

- carga 9 documentos XML del repositorio académico;
- valida cada XML contra un XSD común;
- construye una colección documental en memoria;
- permite listar documentos;
- permite ver el detalle individual de cada documento;
- ejecuta consultas predefinidas;
- permite ejecutar una consulta XPath libre sobre toda la colección.

---

## 3. Estructura del proyecto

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
│       ├── doc003.xml
│       ├── doc004.xml
│       ├── doc005.xml
│       ├── doc006.xml
│       ├── doc007.xml
│       ├── doc008.xml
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

---

## 4. Paso a paso completo de implementación

## Paso 1. Crear la carpeta del proyecto

Crea una carpeta con el nombre del proyecto. Dentro de ella ubica el código fuente, los datos XML, el esquema XSD, las plantillas HTML y el archivo README.

## Paso 2. Definir el caso de estudio

El caso de estudio es un **repositorio académico digital** con tres tipos de documentos:

- artículo en revista;
- ponencia en congreso;
- capítulo de libro.

Cada documento tiene:

- `id`
- `tipo`
- `titulo`
- `anio`
- `autores`
- `palabrasClave`
- `resumen`
- `idioma`
- un bloque específico según el tipo documental.

## Paso 3. Diseñar el esquema XSD

Se construye un esquema único llamado `repositorio_academico.xsd` para validar todos los documentos. El XSD controla:

- atributos obligatorios `id` y `tipo`;
- obligatoriedad de los campos comunes;
- estructura de autores y palabras clave;
- los tres bloques específicos según el tipo documental.

## Paso 4. Construir los 9 documentos XML

Se crean 9 archivos XML válidos:

- 3 artículos en revista;
- 3 ponencias;
- 3 capítulos de libro.

## Paso 5. Implementar el módulo de lógica XML

El archivo `xml_repository.py` resuelve la parte más importante del laboratorio:

- cargar el XSD;
- validar cada XML;
- transformar cada documento a un objeto Python;
- ejecutar consultas por año, autor, tipo y palabra clave;
- construir una colección XML temporal para consultas XPath libres.

## Paso 6. Implementar la aplicación web

El archivo `app.py` define las rutas Flask:

- `/` inicio
- `/documentos` listado
- `/documentos/<id>` detalle
- `/consultas` ejecución de consultas
- `/health` verificación de salud de la app

## Paso 7. Crear la interfaz HTML

Las plantillas Jinja2 permiten mostrar:

- resumen general;
- tabla de documentos;
- detalle por documento;
- formulario de consultas;
- resultados de cada consulta.

## Paso 8. Añadir estilos CSS

Se incluye un archivo `styles.css` simple para que la interfaz sea clara, limpia y fácil de evaluar.

## Paso 9. Probar localmente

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

Abrir:

```text
http://127.0.0.1:5000
```

## Paso 10. Subir a GitHub

1. Inicializar repositorio.
2. Crear `.gitignore`.
3. Hacer commit inicial.
4. Crear repositorio remoto en GitHub.
5. Subir el proyecto.

Comandos típicos:

```bash
git init
git add .
git commit -m "Primera versión del laboratorio XML web"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/lab_xml_web_solucion.git
git push -u origin main
```

## Paso 11. Desplegar públicamente

Una configuración mínima para un servicio web Python es:

- **Build command:** `pip install -r requirements.txt`
- **Start command:** `gunicorn app:app`

Una vez desplegada, el docente solo necesita:

- abrir la URL pública;
- navegar por los documentos;
- ejecutar consultas;
- revisar el repositorio en GitHub.

---

## 5. Resultado esperado al probar la solución

Si todo está correcto, deberías poder validar lo siguiente:

- total de documentos: **9**;
- documentos por tipo: **3 artículos**, **3 ponencias**, **3 capítulos**;
- total de autores únicos: **10**;
- publicados después de 2022: **6 documentos**;
- autor `Ana Torres`: **DOC001** y **DOC003**;
- palabra clave `XML`: **DOC001, DOC003, DOC005 y DOC007**;
- XPath `count(//documento)`: **9**;
- XPath `//titulo/text()`: devuelve la lista de títulos.

---

## 6. Código completo del proyecto

## 6.1. `requirements.txt`

```txt
Flask>=3.0,<4.0
lxml>=6.0,<7.0
gunicorn>=23.0,<24.0
```

## 6.2. `.gitignore`

```gitignore
__pycache__/
*.pyc
.venv/
.env
.DS_Store
```

## 6.3. `app.py`

```python
from __future__ import annotations

import os
from flask import Flask, render_template, request
from xml_repository import (
    cargar_documentos,
    consulta_cantidad_por_tipo,
    consulta_metadatos_por_tipo,
    consulta_por_autor,
    consulta_por_palabra_clave,
    consulta_publicados_despues,
    consulta_xpath_sobre_coleccion,
    obtener_documento_por_id,
    resumen_general,
)

app = Flask(__name__)


TIPOS_DOCUMENTO = {
    'articulo_revista': 'Artículo en revista',
    'ponencia_congreso': 'Ponencia en congreso',
    'capitulo_libro': 'Capítulo de libro',
}


def obtener_contexto_base() -> dict:
    documentos = cargar_documentos()
    resumen = resumen_general(documentos)
    return {
        'documentos': documentos,
        'resumen': resumen,
        'tipos_documento': TIPOS_DOCUMENTO,
    }


@app.route('/')
def inicio():
    contexto = obtener_contexto_base()
    return render_template('index.html', **contexto)


@app.route('/documentos')
def documentos():
    contexto = obtener_contexto_base()
    return render_template('documentos.html', **contexto)


@app.route('/documentos/<doc_id>')
def detalle_documento(doc_id: str):
    contexto = obtener_contexto_base()
    documento = obtener_documento_por_id(contexto['documentos'], doc_id)
    if documento is None:
        return render_template('error.html', mensaje='No se encontró el documento solicitado.'), 404
    return render_template('documento.html', documento=documento, tipos_documento=TIPOS_DOCUMENTO)


@app.route('/consultas', methods=['GET', 'POST'])
def consultas():
    contexto = obtener_contexto_base()
    resultado = None
    titulo_resultado = None
    expresion = None

    if request.method == 'POST':
        consulta = request.form.get('consulta', '')
        parametro = request.form.get('parametro', '').strip()

        if consulta == 'despues_anio':
            anio = int(parametro)
            resultado = consulta_publicados_despues(contexto['documentos'], anio)
            titulo_resultado = f'Documentos publicados después de {anio}'
        elif consulta == 'por_autor':
            resultado = consulta_por_autor(contexto['documentos'], parametro)
            titulo_resultado = f'Documentos del autor: {parametro}'
        elif consulta == 'por_tipo':
            resultado = consulta_cantidad_por_tipo(contexto['documentos'])
            titulo_resultado = 'Cantidad de documentos por tipo'
        elif consulta == 'por_palabra_clave':
            resultado = consulta_por_palabra_clave(contexto['documentos'], parametro)
            titulo_resultado = f'Documentos con la palabra clave: {parametro}'
        elif consulta == 'metadatos_tipo':
            resultado = consulta_metadatos_por_tipo(contexto['documentos'], parametro)
            titulo_resultado = f'Metadatos específicos para el tipo: {TIPOS_DOCUMENTO.get(parametro, parametro)}'
        elif consulta == 'xpath_libre':
            expresion = parametro
            resultado = consulta_xpath_sobre_coleccion(parametro)
            titulo_resultado = 'Resultado de la consulta XPath libre sobre la colección'

    return render_template(
        'consultas.html',
        **contexto,
        resultado=resultado,
        titulo_resultado=titulo_resultado,
        expresion=expresion,
    )


@app.route('/health')
def health():
    return {'status': 'ok'}, 200


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
```

## 6.4. `xml_repository.py`

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
from lxml import etree

BASE_DIR = Path(__file__).resolve().parent
XML_DIR = BASE_DIR / "data" / "xml"
XSD_PATH = BASE_DIR / "data" / "xsd" / "repositorio_academico.xsd"


@dataclass
class Documento:
    id: str
    tipo: str
    titulo: str
    anio: int
    autores: list[dict[str, str]]
    palabras_clave: list[str]
    resumen: str
    idioma: str
    detalle: dict[str, Any]
    archivo: str


def cargar_xsd() -> etree.XMLSchema:
    xsd_doc = etree.parse(str(XSD_PATH))
    return etree.XMLSchema(xsd_doc)


def validar_xml(xml_path: Path, schema: etree.XMLSchema) -> tuple[bool, list[str]]:
    tree = etree.parse(str(xml_path))
    is_valid = schema.validate(tree)
    errores = [str(error) for error in schema.error_log]
    return is_valid, errores


def _texto(elemento: etree._Element | None, xpath: str, default: str = "") -> str:
    if elemento is None:
        return default
    resultado = elemento.xpath(xpath)
    if not resultado:
        return default
    valor = resultado[0]
    if isinstance(valor, etree._Element):
        return (valor.text or "").strip()
    return str(valor).strip()


def _lista_textos(elemento: etree._Element | None, xpath: str) -> list[str]:
    if elemento is None:
        return []
    resultado = elemento.xpath(xpath)
    valores: list[str] = []
    for item in resultado:
        if isinstance(item, etree._Element):
            texto = (item.text or "").strip()
        else:
            texto = str(item).strip()
        if texto:
            valores.append(texto)
    return valores


def _detalle_especifico(root: etree._Element, tipo: str) -> dict[str, Any]:
    if tipo == 'articulo_revista':
        nodo = root.find('articuloRevista')
        return {
            'revista': _texto(nodo, 'nombreRevista/text()'),
            'volumen': _texto(nodo, 'volumen/text()'),
            'numero': _texto(nodo, 'numero/text()'),
            'doi': _texto(nodo, 'doi/text()'),
        }
    if tipo == 'ponencia_congreso':
        nodo = root.find('ponenciaCongreso')
        return {
            'evento': _texto(nodo, 'nombreEvento/text()'),
            'ciudad': _texto(nodo, 'ciudad/text()'),
            'pais': _texto(nodo, 'pais/text()'),
            'fecha_evento': _texto(nodo, 'fechaEvento/text()'),
        }
    if tipo == 'capitulo_libro':
        nodo = root.find('capituloLibro')
        return {
            'titulo_libro': _texto(nodo, 'tituloLibro/text()'),
            'isbn': _texto(nodo, 'isbn/text()'),
            'editorial': _texto(nodo, 'editorial/text()'),
            'paginas': _texto(nodo, 'paginas/text()'),
        }
    return {}


def convertir_a_documento(xml_path: Path) -> Documento:
    tree = etree.parse(str(xml_path))
    root = tree.getroot()
    tipo = root.get('tipo', '')
    autores = []
    for autor in root.xpath('./autores/autor'):
        autores.append({
            'id': autor.get('id', ''),
            'nombre': _texto(autor, 'nombre/text()'),
            'afiliacion': _texto(autor, 'afiliacion/text()'),
        })

    return Documento(
        id=root.get('id', ''),
        tipo=tipo,
        titulo=_texto(root, './titulo/text()'),
        anio=int(_texto(root, './anio/text()', '0')),
        autores=autores,
        palabras_clave=_lista_textos(root, './palabrasClave/palabra/text()'),
        resumen=_texto(root, './resumen/text()'),
        idioma=_texto(root, './idioma/text()'),
        detalle=_detalle_especifico(root, tipo),
        archivo=xml_path.name,
    )


def cargar_documentos() -> list[Documento]:
    schema = cargar_xsd()
    documentos: list[Documento] = []
    errores: list[str] = []
    for xml_path in sorted(XML_DIR.glob('*.xml')):
        valido, detalle_errores = validar_xml(xml_path, schema)
        if not valido:
            errores.extend([f'{xml_path.name}: {e}' for e in detalle_errores])
            continue
        documentos.append(convertir_a_documento(xml_path))
    if errores:
        raise ValueError('Errores de validación XML/XSD\n' + '\n'.join(errores))
    return documentos


def resumen_general(documentos: list[Documento]) -> dict[str, Any]:
    conteo: dict[str, int] = {}
    autores: set[str] = set()
    for doc in documentos:
        conteo[doc.tipo] = conteo.get(doc.tipo, 0) + 1
        for autor in doc.autores:
            autores.add(autor['nombre'])
    return {
        'total_documentos': len(documentos),
        'tipos': conteo,
        'total_autores': len(autores),
    }


def obtener_documento_por_id(documentos: list[Documento], doc_id: str) -> Documento | None:
    for doc in documentos:
        if doc.id == doc_id:
            return doc
    return None


def consulta_publicados_despues(documentos: list[Documento], anio_minimo: int) -> list[Documento]:
    return [doc for doc in documentos if doc.anio > anio_minimo]


def consulta_por_autor(documentos: list[Documento], nombre_autor: str) -> list[Documento]:
    nombre_autor = nombre_autor.lower().strip()
    return [
        doc for doc in documentos
        if any(nombre_autor in autor['nombre'].lower() for autor in doc.autores)
    ]


def consulta_cantidad_por_tipo(documentos: list[Documento]) -> list[dict[str, Any]]:
    conteo: dict[str, int] = {}
    for doc in documentos:
        conteo[doc.tipo] = conteo.get(doc.tipo, 0) + 1
    return [
        {'tipo': tipo, 'cantidad': cantidad}
        for tipo, cantidad in sorted(conteo.items())
    ]


def consulta_por_palabra_clave(documentos: list[Documento], palabra: str) -> list[Documento]:
    palabra = palabra.lower().strip()
    return [
        doc for doc in documentos
        if any(palabra in item.lower() for item in doc.palabras_clave)
    ]


def consulta_metadatos_por_tipo(documentos: list[Documento], tipo: str) -> list[dict[str, Any]]:
    salida: list[dict[str, Any]] = []
    for doc in documentos:
        if doc.tipo == tipo:
            salida.append({
                'id': doc.id,
                'titulo': doc.titulo,
                'anio': doc.anio,
                **doc.detalle,
            })
    return salida


def consulta_xpath_sobre_coleccion(expresion_xpath: str) -> list[str]:
    """
    Consulta demostrativa: crea una colección en memoria con todos los documentos
    bajo un nodo <repositorio> y ejecuta un XPath sobre ella.
    """
    raiz = etree.Element('repositorio')
    for xml_path in sorted(XML_DIR.glob('*.xml')):
        tree = etree.parse(str(xml_path))
        raiz.append(tree.getroot())
    resultado = raiz.xpath(expresion_xpath)
    salida: list[str] = []
    for item in resultado:
        if isinstance(item, etree._Element):
            salida.append(etree.tostring(item, encoding='unicode', pretty_print=True).strip())
        else:
            salida.append(str(item))
    return salida
```

## 6.5. `data/xsd/repositorio_academico.xsd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" elementFormDefault="qualified">

    <xs:simpleType name="tipoDocumentoType">
        <xs:restriction base="xs:string">
            <xs:enumeration value="articulo_revista"/>
            <xs:enumeration value="ponencia_congreso"/>
            <xs:enumeration value="capitulo_libro"/>
        </xs:restriction>
    </xs:simpleType>

    <xs:complexType name="autorType">
        <xs:sequence>
            <xs:element name="nombre" type="xs:string"/>
            <xs:element name="afiliacion" type="xs:string"/>
        </xs:sequence>
        <xs:attribute name="id" type="xs:string" use="required"/>
    </xs:complexType>

    <xs:complexType name="autoresType">
        <xs:sequence>
            <xs:element name="autor" type="autorType" maxOccurs="unbounded"/>
        </xs:sequence>
    </xs:complexType>

    <xs:complexType name="palabrasClaveType">
        <xs:sequence>
            <xs:element name="palabra" type="xs:string" maxOccurs="unbounded"/>
        </xs:sequence>
    </xs:complexType>

    <xs:complexType name="articuloRevistaType">
        <xs:sequence>
            <xs:element name="nombreRevista" type="xs:string"/>
            <xs:element name="volumen" type="xs:string"/>
            <xs:element name="numero" type="xs:string"/>
            <xs:element name="doi" type="xs:string"/>
        </xs:sequence>
    </xs:complexType>

    <xs:complexType name="ponenciaCongresoType">
        <xs:sequence>
            <xs:element name="nombreEvento" type="xs:string"/>
            <xs:element name="ciudad" type="xs:string"/>
            <xs:element name="pais" type="xs:string"/>
            <xs:element name="fechaEvento" type="xs:date"/>
        </xs:sequence>
    </xs:complexType>

    <xs:complexType name="capituloLibroType">
        <xs:sequence>
            <xs:element name="tituloLibro" type="xs:string"/>
            <xs:element name="isbn" type="xs:string"/>
            <xs:element name="editorial" type="xs:string"/>
            <xs:element name="paginas" type="xs:string"/>
        </xs:sequence>
    </xs:complexType>

    <xs:element name="documento">
        <xs:complexType>
            <xs:sequence>
                <xs:element name="titulo" type="xs:string"/>
                <xs:element name="anio" type="xs:gYear"/>
                <xs:element name="autores" type="autoresType"/>
                <xs:element name="palabrasClave" type="palabrasClaveType"/>
                <xs:element name="resumen" type="xs:string"/>
                <xs:element name="idioma" type="xs:string"/>
                <xs:choice>
                    <xs:element name="articuloRevista" type="articuloRevistaType"/>
                    <xs:element name="ponenciaCongreso" type="ponenciaCongresoType"/>
                    <xs:element name="capituloLibro" type="capituloLibroType"/>
                </xs:choice>
            </xs:sequence>
            <xs:attribute name="id" type="xs:string" use="required"/>
            <xs:attribute name="tipo" type="tipoDocumentoType" use="required"/>
        </xs:complexType>
    </xs:element>
</xs:schema>
```

## 6.6. Documentos XML

### `doc001.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC001" tipo="articulo_revista">
    <titulo>Uso de XML para intercambio de datos académicos</titulo>
    <anio>2024</anio>
    <autores>
        <autor id="A01"><nombre>Ana Torres</nombre><afiliacion>UNIR</afiliacion></autor>
        <autor id="A02"><nombre>Carlos Pérez</nombre><afiliacion>Universidad del Norte</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>XML</palabra>
        <palabra>interoperabilidad</palabra>
        <palabra>educación superior</palabra>
    </palabrasClave>
    <resumen>Se analiza el uso de XML como formato de intercambio de información académica.</resumen>
    <idioma>es</idioma>
    <articuloRevista>
        <nombreRevista>Revista Iberoamericana de Informática</nombreRevista>
        <volumen>12</volumen>
        <numero>2</numero>
        <doi>10.1000/xml-001</doi>
    </articuloRevista>
</documento>
```
### `doc002.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC002" tipo="articulo_revista">
    <titulo>Validación de documentos con XSD en repositorios institucionales</titulo>
    <anio>2023</anio>
    <autores>
        <autor id="A03"><nombre>Luisa Gómez</nombre><afiliacion>Universidad de Antioquia</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>XSD</palabra>
        <palabra>validación</palabra>
        <palabra>repositorios</palabra>
    </palabrasClave>
    <resumen>El artículo propone una estructura de validación documental apoyada en XSD.</resumen>
    <idioma>es</idioma>
    <articuloRevista>
        <nombreRevista>Journal of Structured Data</nombreRevista>
        <volumen>8</volumen>
        <numero>1</numero>
        <doi>10.1000/xml-002</doi>
    </articuloRevista>
</documento>
```
### `doc003.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC003" tipo="articulo_revista">
    <titulo>Modelado semiestructurado en sistemas documentales universitarios</titulo>
    <anio>2022</anio>
    <autores>
        <autor id="A04"><nombre>María Rodríguez</nombre><afiliacion>Universidad Nacional</afiliacion></autor>
        <autor id="A01"><nombre>Ana Torres</nombre><afiliacion>UNIR</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>modelado</palabra>
        <palabra>XML</palabra>
        <palabra>repositorios digitales</palabra>
    </palabrasClave>
    <resumen>Se presenta una propuesta de modelado semiestructurado para repositorios académicos.</resumen>
    <idioma>es</idioma>
    <articuloRevista>
        <nombreRevista>Datos y Conocimiento</nombreRevista>
        <volumen>5</volumen>
        <numero>4</numero>
        <doi>10.1000/xml-003</doi>
    </articuloRevista>
</documento>
```
### `doc004.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC004" tipo="ponencia_congreso">
    <titulo>Consulta de documentos XML mediante XPath en entornos web</titulo>
    <anio>2024</anio>
    <autores>
        <autor id="A05"><nombre>Jorge Salazar</nombre><afiliacion>Universidad EAFIT</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>XPath</palabra>
        <palabra>consultas</palabra>
        <palabra>web</palabra>
    </palabrasClave>
    <resumen>Trabajo presentado sobre consulta de colecciones XML en aplicaciones web.</resumen>
    <idioma>es</idioma>
    <ponenciaCongreso>
        <nombreEvento>Congreso Internacional de Bases de Datos</nombreEvento>
        <ciudad>Medellín</ciudad>
        <pais>Colombia</pais>
        <fechaEvento>2024-09-18</fechaEvento>
    </ponenciaCongreso>
</documento>
```
### `doc005.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC005" tipo="ponencia_congreso">
    <titulo>Estrategias para publicación de repositorios XML en la nube</titulo>
    <anio>2023</anio>
    <autores>
        <autor id="A06"><nombre>Sofía Mendoza</nombre><afiliacion>UNAD</afiliacion></autor>
        <autor id="A02"><nombre>Carlos Pérez</nombre><afiliacion>Universidad del Norte</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>despliegue</palabra>
        <palabra>nube</palabra>
        <palabra>XML</palabra>
    </palabrasClave>
    <resumen>Se discuten estrategias de despliegue para aplicaciones que consumen XML.</resumen>
    <idioma>es</idioma>
    <ponenciaCongreso>
        <nombreEvento>Simposio Latinoamericano de Ingeniería de Software</nombreEvento>
        <ciudad>Bogotá</ciudad>
        <pais>Colombia</pais>
        <fechaEvento>2023-11-04</fechaEvento>
    </ponenciaCongreso>
</documento>
```
### `doc006.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC006" tipo="ponencia_congreso">
    <titulo>Buenas prácticas para colecciones de documentos académicos</titulo>
    <anio>2021</anio>
    <autores>
        <autor id="A07"><nombre>Paula Sánchez</nombre><afiliacion>Universidad del Valle</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>colecciones</palabra>
        <palabra>documentos</palabra>
        <palabra>metadatos</palabra>
    </palabrasClave>
    <resumen>Se exponen criterios para la organización de colecciones documentales académicas.</resumen>
    <idioma>es</idioma>
    <ponenciaCongreso>
        <nombreEvento>Encuentro Colombiano de Datos y Analítica</nombreEvento>
        <ciudad>Cali</ciudad>
        <pais>Colombia</pais>
        <fechaEvento>2021-06-10</fechaEvento>
    </ponenciaCongreso>
</documento>
```
### `doc007.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC007" tipo="capitulo_libro">
    <titulo>Diseño de repositorios XML para ingeniería informática</titulo>
    <anio>2024</anio>
    <autores>
        <autor id="A08"><nombre>Ricardo Díaz</nombre><afiliacion>Universidad de Sevilla</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>repositorios</palabra>
        <palabra>ingeniería informática</palabra>
        <palabra>XML</palabra>
    </palabrasClave>
    <resumen>Capítulo dedicado al diseño de repositorios documentales con XML.</resumen>
    <idioma>es</idioma>
    <capituloLibro>
        <tituloLibro>Sistemas de Información Académica</tituloLibro>
        <isbn>978-84-0000-001-1</isbn>
        <editorial>Editorial Académica Global</editorial>
        <paginas>55-74</paginas>
    </capituloLibro>
</documento>
```
### `doc008.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC008" tipo="capitulo_libro">
    <titulo>Integración de XSD en flujos de aseguramiento de calidad</titulo>
    <anio>2022</anio>
    <autores>
        <autor id="A03"><nombre>Luisa Gómez</nombre><afiliacion>Universidad de Antioquia</afiliacion></autor>
        <autor id="A09"><nombre>Fernando López</nombre><afiliacion>Universidad de Córdoba</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>XSD</palabra>
        <palabra>calidad</palabra>
        <palabra>validación</palabra>
    </palabrasClave>
    <resumen>Se describen prácticas para integrar XSD en procesos de calidad de datos.</resumen>
    <idioma>es</idioma>
    <capituloLibro>
        <tituloLibro>Calidad de Datos y Gobernanza</tituloLibro>
        <isbn>978-84-0000-002-8</isbn>
        <editorial>Editorial Universitaria</editorial>
        <paginas>101-126</paginas>
    </capituloLibro>
</documento>
```
### `doc009.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<documento id="DOC009" tipo="capitulo_libro">
    <titulo>Consulta avanzada de metadatos académicos con XPath</titulo>
    <anio>2023</anio>
    <autores>
        <autor id="A10"><nombre>Elena Muñoz</nombre><afiliacion>Universidad de Granada</afiliacion></autor>
        <autor id="A05"><nombre>Jorge Salazar</nombre><afiliacion>Universidad EAFIT</afiliacion></autor>
    </autores>
    <palabrasClave>
        <palabra>XPath</palabra>
        <palabra>metadatos</palabra>
        <palabra>recuperación de información</palabra>
    </palabrasClave>
    <resumen>Se estudia el uso de XPath para recuperación de metadatos académicos.</resumen>
    <idioma>es</idioma>
    <capituloLibro>
        <tituloLibro>Minería y Recuperación de Información</tituloLibro>
        <isbn>978-84-0000-003-5</isbn>
        <editorial>TechBooks</editorial>
        <paginas>201-225</paginas>
    </capituloLibro>
</documento>
```


## 6.7. `templates/base.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Repositorio XML{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
</head>
<body>
<header>
    <div class="container">
        <h1>Repositorio académico XML</h1>
        <p>Aplicación de referencia para el Laboratorio 1 de Bases de Datos Avanzadas</p>
        <nav>
            <a href="{{ url_for('inicio') }}">Inicio</a>
            <a href="{{ url_for('documentos') }}">Documentos</a>
            <a href="{{ url_for('consultas') }}">Consultas</a>
        </nav>
    </div>
</header>
<main class="container">
    {% block content %}{% endblock %}
</main>
<footer>
    <div class="container">
        <p>UNIR · Solución de referencia docente · XML + XSD + XPath + Web</p>
    </div>
</footer>
</body>
</html>
```

## 6.8. `templates/index.html`

```html
{% extends 'base.html' %}
{% block title %}Inicio{% endblock %}
{% block content %}
<section class="card">
    <h2>Resumen del repositorio</h2>
    <ul>
        <li><strong>Total de documentos:</strong> {{ resumen.total_documentos }}</li>
        <li><strong>Total de autores únicos:</strong> {{ resumen.total_autores }}</li>
    </ul>
    <h3>Documentos por tipo</h3>
    <ul>
        {% for tipo, cantidad in resumen.tipos.items() %}
        <li>{{ tipos_documento.get(tipo, tipo) }}: {{ cantidad }}</li>
        {% endfor %}
    </ul>
</section>

<section class="grid-2">
    <article class="card">
        <h2>¿Qué valida esta aplicación?</h2>
        <p>Esta solución permite demostrar que los documentos XML del caso de estudio están bien estructurados, se validan con XSD y pueden consultarse mediante expresiones XPath integradas en una aplicación web.</p>
    </article>
    <article class="card">
        <h2>¿Cómo usarla?</h2>
        <ol>
            <li>Revisa el listado de documentos.</li>
            <li>Abre uno de los registros para validar el detalle.</li>
            <li>Ejecuta las consultas predefinidas o una consulta XPath libre.</li>
        </ol>
    </article>
</section>
{% endblock %}
```

## 6.9. `templates/documentos.html`

```html
{% extends 'base.html' %}
{% block title %}Documentos{% endblock %}
{% block content %}
<section class="card">
    <h2>Listado de documentos</h2>
    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Título</th>
                <th>Tipo</th>
                <th>Año</th>
                <th>Idioma</th>
                <th>Acción</th>
            </tr>
        </thead>
        <tbody>
            {% for doc in documentos %}
            <tr>
                <td>{{ doc.id }}</td>
                <td>{{ doc.titulo }}</td>
                <td>{{ tipos_documento.get(doc.tipo, doc.tipo) }}</td>
                <td>{{ doc.anio }}</td>
                <td>{{ doc.idioma }}</td>
                <td><a href="{{ url_for('detalle_documento', doc_id=doc.id) }}">Ver detalle</a></td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</section>
{% endblock %}
```

## 6.10. `templates/documento.html`

```html
{% extends 'base.html' %}
{% block title %}Detalle del documento{% endblock %}
{% block content %}
<section class="card">
    <h2>{{ documento.titulo }}</h2>
    <p><strong>ID:</strong> {{ documento.id }}</p>
    <p><strong>Tipo:</strong> {{ tipos_documento.get(documento.tipo, documento.tipo) }}</p>
    <p><strong>Año:</strong> {{ documento.anio }}</p>
    <p><strong>Idioma:</strong> {{ documento.idioma }}</p>
    <p><strong>Resumen:</strong> {{ documento.resumen }}</p>

    <h3>Autores</h3>
    <ul>
        {% for autor in documento.autores %}
        <li>{{ autor.nombre }} — {{ autor.afiliacion }}</li>
        {% endfor %}
    </ul>

    <h3>Palabras clave</h3>
    <ul>
        {% for palabra in documento.palabras_clave %}
        <li>{{ palabra }}</li>
        {% endfor %}
    </ul>

    <h3>Metadatos específicos</h3>
    <ul>
        {% for clave, valor in documento.detalle.items() %}
        <li><strong>{{ clave.replace('_', ' ').title() }}:</strong> {{ valor }}</li>
        {% endfor %}
    </ul>
</section>
{% endblock %}
```

## 6.11. `templates/consultas.html`

```html
{% extends 'base.html' %}
{% block title %}Consultas{% endblock %}
{% block content %}
<section class="card">
    <h2>Consultas del laboratorio</h2>
    <form method="post" class="form-grid">
        <label for="consulta">Tipo de consulta</label>
        <select name="consulta" id="consulta" required>
            <option value="despues_anio">Documentos publicados después de un año</option>
            <option value="por_autor">Documentos de un autor</option>
            <option value="por_tipo">Cantidad de documentos por tipo</option>
            <option value="por_palabra_clave">Documentos por palabra clave</option>
            <option value="metadatos_tipo">Metadatos por tipo documental</option>
            <option value="xpath_libre">Consulta XPath libre sobre la colección</option>
        </select>

        <label for="parametro">Parámetro</label>
        <input type="text" name="parametro" id="parametro" placeholder="Ej.: 2022, Ana Torres, XML, articulo_revista, //titulo/text()">

        <button type="submit">Ejecutar consulta</button>
    </form>

    <p class="hint">Para <strong>cantidad por tipo</strong> el parámetro puede dejarse vacío. Para <strong>metadatos por tipo</strong> usa uno de estos valores: <code>articulo_revista</code>, <code>ponencia_congreso</code> o <code>capitulo_libro</code>.</p>
</section>

{% if resultado is not none %}
<section class="card">
    <h2>{{ titulo_resultado }}</h2>
    {% if expresion %}
    <p><strong>XPath ejecutado:</strong> <code>{{ expresion }}</code></p>
    {% endif %}

    {% if resultado|length == 0 %}
        <p>No se encontraron resultados.</p>
    {% else %}
        {% if resultado[0].__class__.__name__ == 'Documento' %}
            <ul>
            {% for doc in resultado %}
                <li><strong>{{ doc.id }}</strong> — {{ doc.titulo }} ({{ doc.anio }})</li>
            {% endfor %}
            </ul>
        {% elif resultado[0] is mapping %}
            <div class="result-list">
            {% for item in resultado %}
                <pre>{{ item }}</pre>
            {% endfor %}
            </div>
        {% else %}
            <div class="result-list">
            {% for item in resultado %}
                <pre>{{ item }}</pre>
            {% endfor %}
            </div>
        {% endif %}
    {% endif %}
</section>
{% endif %}
{% endblock %}
```

## 6.12. `templates/error.html`

```html
{% extends 'base.html' %}
{% block title %}Error{% endblock %}
{% block content %}
<section class="card">
    <h2>Error</h2>
    <p>{{ mensaje }}</p>
</section>
{% endblock %}
```

## 6.13. `static/styles.css`

```css
body {
    margin: 0;
    font-family: Arial, Helvetica, sans-serif;
    background: #f4f6f8;
    color: #1f2937;
}

header {
    background: #0f172a;
    color: white;
    padding: 1.5rem 0;
}

header h1, header p {
    margin: 0.2rem 0;
}

nav {
    margin-top: 1rem;
}

nav a {
    color: white;
    text-decoration: none;
    margin-right: 1rem;
    font-weight: bold;
}

.container {
    width: min(1100px, 92%);
    margin: 0 auto;
}

main {
    padding: 2rem 0;
}

.card {
    background: white;
    border-radius: 12px;
    padding: 1.25rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.08);
}

.grid-2 {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1rem;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 0.75rem;
    border-bottom: 1px solid #e5e7eb;
    text-align: left;
}

.form-grid {
    display: grid;
    gap: 0.75rem;
}

input, select, button {
    padding: 0.75rem;
    border-radius: 8px;
    border: 1px solid #cbd5e1;
    font-size: 1rem;
}

button {
    background: #2563eb;
    color: white;
    border: none;
    cursor: pointer;
}

button:hover {
    background: #1d4ed8;
}

.result-list pre {
    background: #111827;
    color: #f9fafb;
    padding: 1rem;
    border-radius: 8px;
    overflow-x: auto;
}

.hint {
    color: #475569;
    font-size: 0.95rem;
}

footer {
    background: #e5e7eb;
    padding: 1rem 0;
    font-size: 0.9rem;
}
```

## 6.14. `README.md`

```md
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
```

---

## 7. Pruebas funcionales recomendadas

Para validar antes de publicar la actividad a los estudiantes, te recomiendo hacer esta secuencia:

1. Abrir la página principal.
2. Verificar que el conteo inicial sea 9 documentos.
3. Ir al listado de documentos.
4. Abrir el detalle de `DOC001`.
5. Ejecutar en la sección de consultas:
   - `despues_anio` con `2022`
   - `por_autor` con `Ana Torres`
   - `por_tipo` sin parámetro
   - `por_palabra_clave` con `XML`
   - `metadatos_tipo` con `articulo_revista`
   - `xpath_libre` con `//titulo/text()`
   - `xpath_libre` con `count(//documento)`
6. Verificar que los resultados coincidan con lo esperado.
7. Confirmar que el repositorio GitHub contiene exactamente los mismos archivos que la URL pública está sirviendo.

---

## 8. Qué cambiaría si esta versión se entrega a estudiantes

Si decides usar esta solución como base para la actividad, te recomiendo:

- **no** entregarles este documento completo;
- sí usarlo como guía de prueba docente;
- cambiar los datos XML por otros diferentes si no quieres que el caso quede completamente resuelto;
- mantener el mismo alcance técnico;
- dejar que el estudiantado elija stack, o imponer Python + Flask si quieres uniformidad.

---

## 9. Recomendación final como docente

Esta versión es útil porque te permite validar rápidamente:

- si el alcance de la actividad es razonable;
- si la exigencia técnica es compatible con un curso de pregrado;
- si el producto final puede evaluarse completamente en modalidad virtual;
- si GitHub + URL pública + PDF son suficientes como evidencias.

También te deja una base muy buena para construir la rúbrica definitiva y para preparar tu propia demo antes de publicar la guía a los estudiantes.
