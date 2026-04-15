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
