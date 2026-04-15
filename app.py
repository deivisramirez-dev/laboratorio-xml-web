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
