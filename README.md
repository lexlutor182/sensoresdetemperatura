# GP08 – Explorador interactivo de arquitectura I/O

Aplicación educativa en Streamlit para el proyecto de control térmico de un tanque industrial de agua.

## Función nueva
En la pestaña **Fichas técnicas interactivas**, selecciona un componente en el panel izquierdo. La imagen y los datos técnicos aparecen a la derecha en secciones desplegables:
- Ficha técnica general
- Interfaz y conexión
- Observaciones y datos por confirmar
- Función dentro del proyecto

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar en Streamlit Community Cloud
1. Sube el contenido de esta carpeta a un repositorio público de GitHub.
2. En https://share.streamlit.io crea una aplicación nueva.
3. Selecciona tu repositorio y la rama `main`.
4. En **Main file path** escribe `app.py`.
5. Pulsa **Deploy**.

## Importante
Aplicación educativa: no se comunica con un PLC físico ni acciona maquinaria. Direcciones, referencias y parámetros marcados como orientativos deben verificarse con las hojas de datos y la configuración real.
