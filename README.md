# Explorador interactivo de arquitectura I/O – GP08

Aplicación educativa en Python y Streamlit para el proyecto de control térmico de un tanque industrial de agua.

## Archivos
- `app.py`: aplicación Streamlit, diagrama, explorador de fichas y tabla I/O.
- `dispositivos.json`: datos de sensores, actuadores, PLC, módulos e interfaces.
- `assets/`: imágenes esquemáticas individuales de cada componente.
- `requirements.txt`: dependencias para Streamlit Community Cloud.

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar en GitHub y Streamlit Community Cloud
1. Crea un repositorio en GitHub.
2. Descomprime este ZIP y sube al repositorio `app.py`, `dispositivos.json`, `requirements.txt`, `README.md` y la carpeta `assets/`.
3. En Streamlit Community Cloud selecciona **New app**.
4. Conecta el repositorio, selecciona la rama (normalmente `main`) y el archivo principal `app.py`.
5. Pulsa **Deploy**.

## Importante
Las imágenes de `assets/` son esquemas referenciales preparados para identificar cada componente; no son fotografías ni sustituyen las hojas de datos del fabricante. Los modelos, rangos, alimentación y direcciones marcados como referenciales deben confirmarse con la referencia comercial exacta y la configuración real en TIA Portal. La aplicación no se comunica con un PLC físico ni acciona maquinaria.
