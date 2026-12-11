import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Explorador I/O | GP08", page_icon="⚙️", layout="wide")
ROOT=Path(__file__).parent
with (ROOT/"dispositivos.json").open(encoding="utf-8") as f: devices=json.load(f)
COLORS={"DI":"#2563eb","DO":"#ea580c","AI":"#0891b2","AO":"#7c3aed","HSC":"#15803d","DO + AO":"#7c3aed","POWER":"#64748b","PLC":"#0f766e","PROTECT":"#b91c1c"}
SIGNALS={"DI":"Entrada digital","DO":"Salida digital","AI":"Entrada analógica","AO":"Salida analógica","HSC":"Contador rápido","DO + AO":"Mando digital + referencia analógica","POWER":"Alimentación","PLC":"Controlador","PROTECT":"Protección"}
st.markdown("""<style>
.block-container{padding-top:1.4rem;padding-bottom:2rem}.hero{padding:1.4rem 1.6rem;border-radius:16px;color:white;background:linear-gradient(115deg,#10283f,#155e75);margin-bottom:1rem}.hero h1{margin:0 0 .35rem;font-size:2rem}.hero p{margin:.2rem 0;opacity:.9}.metric{background:#f1f5f9;padding:14px;border-radius:12px;text-align:center;color:#0f2942}.metric strong{display:block;font-size:1.7rem}.note{color:#64748b;font-size:.9rem}
</style>
<div class="hero"><h1>⚙️ Explorador interactivo de arquitectura I/O</h1><p>PROYECTO INTEGRADOR GP08 · Mecatrónica Industrial · IV semestre</p><p>Sistema de control térmico de un tanque industrial de agua · PLC Siemens S7-1200</p></div>""",unsafe_allow_html=True)
# indicadores
sensors=sum(d["categoria"]=="Sensor" for d in devices); actuators=sum(d["categoria"]=="Actuador" for d in devices)
c1,c2,c3,c4=st.columns(4)
for c,v,l in [(c1,len(devices),"Componentes documentados"),(c2,sensors,"Sensores"),(c3,actuators,"Actuadores"),(c4,5,"Categorías de señal I/O")]: c.markdown(f'<div class="metric"><strong>{v}</strong>{l}</div>',unsafe_allow_html=True)
st.write("")
t1,t2,t3,t4=st.tabs(["🏭 Proceso y arquitectura","🔎 Fichas técnicas","📋 Tabla I/O","🛡️ Seguridad y referencias"])
with t1:
 st.subheader("Sistema de control térmico")
 st.markdown("""<div style='border:1px solid #dbe4ee;border-radius:14px;padding:14px;background:#f8fafc'>
 <svg viewBox='0 0 1000 430' width='100%' role='img' aria-label='Diagrama conceptual del tanque y PLC'>
 <defs><marker id='a' markerWidth='8' markerHeight='8' refX='5' refY='3' orient='auto'><path d='M0,0 L0,6 L6,3 z' fill='#64748b'/></marker></defs>
 <rect x='365' y='85' width='260' height='245' rx='28' fill='#dbeafe' stroke='#1d4ed8' stroke-width='5'/><path d='M370 220 Q430 205 495 220 T620 220 L620 320 L370 320 Z' fill='#38bdf8' opacity='.75'/>
 <text x='495' y='155' text-anchor='middle' font-size='22' font-weight='bold' fill='#123'>TANQUE INDUSTRIAL</text><text x='495' y='180' text-anchor='middle' font-size='15' fill='#123'>Agua · control térmico</text><rect x='460' y='265' width='70' height='12' rx='5' fill='#ea580c'/><text x='495' y='355' text-anchor='middle' font-size='14' fill='#334155'>Calentador Y01</text>
 <rect x='35' y='80' width='230' height='60' rx='10' fill='#cffafe' stroke='#0891b2'/><text x='150' y='105' text-anchor='middle' font-size='16' font-weight='bold' fill='#164e63'>S01 · PT100</text><text x='150' y='125' text-anchor='middle' font-size='12' fill='#164e63'>Temperatura · AI</text>
 <rect x='35' y='165' width='230' height='60' rx='10' fill='#cffafe' stroke='#0891b2'/><text x='150' y='190' text-anchor='middle' font-size='16' font-weight='bold' fill='#164e63'>S02 · Ultrasónico</text><text x='150' y='210' text-anchor='middle' font-size='12' fill='#164e63'>Nivel · AI</text>
 <rect x='35' y='250' width='230' height='60' rx='10' fill='#dcfce7' stroke='#15803d'/><text x='150' y='275' text-anchor='middle' font-size='16' font-weight='bold' fill='#14532d'>S03 · Caudalímetro</text><text x='150' y='295' text-anchor='middle' font-size='12' fill='#14532d'>Caudal · HSC</text>
 <rect x='735' y='80' width='230' height='60' rx='10' fill='#dbeafe' stroke='#2563eb'/><text x='850' y='105' text-anchor='middle' font-size='16' font-weight='bold' fill='#1e3a8a'>S04 · Flotador</text><text x='850' y='125' text-anchor='middle' font-size='12' fill='#1e3a8a'>Nivel mínimo · DI</text>
 <rect x='735' y='180' width='230' height='65' rx='10' fill='#fef3c7' stroke='#d97706'/><text x='850' y='207' text-anchor='middle' font-size='18' font-weight='bold' fill='#78350f'>PLC S7-1200</text><text x='850' y='228' text-anchor='middle' font-size='12' fill='#78350f'>Procesamiento y control</text>
 <rect x='735' y='285' width='230' height='60' rx='10' fill='#ffedd5' stroke='#ea580c'/><text x='850' y='310' text-anchor='middle' font-size='16' font-weight='bold' fill='#9a3412'>Y01 · Y02 · Y03</text><text x='850' y='330' text-anchor='middle' font-size='12' fill='#9a3412'>Calor · bomba · válvula</text>
 <path d='M265 110 L340 110 L340 160 L365 160 M265 195 L330 195 L330 245 L365 245 M265 280 L330 280 L330 285 L365 285' stroke='#0891b2' stroke-width='3' fill='none' marker-end='url(#a)'/><path d='M625 170 L690 170 L690 212 L735 212 M625 280 L690 280 L690 315 L735 315 M735 110 L690 110 L690 160 L625 160' stroke='#64748b' stroke-width='3' fill='none' marker-end='url(#a)'/>
 <text x='500' y='35' text-anchor='middle' font-size='15' fill='#475569'>Sensores → módulos I/O → PLC → interfaces y actuadores</text></svg></div>""",unsafe_allow_html=True)
 st.warning("Diagrama conceptual educativo. No representa el cableado de potencia ni una conexión real al PLC.")
 st.subheader("Secuencia de funcionamiento")
 for i,s in enumerate(["El operador establece la consigna de temperatura (referencia: 70 °C).","La electroválvula permite el ingreso de agua al tanque.","El PT100 con transmisor mide la temperatura.","El ultrasónico supervisa el nivel del agua.","El flotador confirma el nivel mínimo seguro.","El caudalímetro genera pulsos para el conteo rápido.","El PLC valida nivel y circulación antes de habilitar el calentador.","El PLC gobierna el contactor o SSR del calentador.","La bomba circula el agua; el variador puede recibir referencia analógica.","Al alcanzar la consigna, el PLC desactiva el calentamiento."] ,1): st.write(f"**{i}.** {s}")
with t2:
 st.subheader("Buscar y seleccionar un componente")
 q=st.text_input("Buscar por TAG, nombre o variable",placeholder="Ej. S01, PT100, temperatura...")
 cats=sorted(set(d["categoria"] for d in devices)); chosen_cat=st.multiselect("Categoría",cats,default=cats)
 sigs=st.multiselect("Tipo de señal",["DI","DO","AI","AO","HSC","DO + AO","POWER","PLC","PROTECT"],default=["DI","DO","AI","AO","HSC","DO + AO","POWER","PLC","PROTECT"])
 filtered=[d for d in devices if d["categoria"] in chosen_cat and d["senal"] in sigs and q.lower() in (d["tag"]+" "+d["nombre"]+" "+d["variable"]).lower()]
 if filtered:
  labels=[f'{d["tag"]} · {d["nombre"]} ({d["senal"]})' for d in filtered]
  selected_label=st.selectbox("Componente",labels); selected=filtered[labels.index(selected_label)]
  left,right=st.columns([1,1.5],gap="large")
  with left:
   st.image(str(ROOT/selected["imagen"]),use_container_width=True)
   st.caption("Imagen esquemática referencial elaborada para el proyecto; revisar fotografía y ficha del fabricante antes de compra o montaje.")
  with right:
   color=COLORS.get(selected["senal"],"#475569"); st.markdown(f'<span style="background:{color};color:white;padding:5px 10px;border-radius:20px;font-weight:700">{selected["senal"]} · {SIGNALS.get(selected["senal"],selected["categoria"])}</span>',unsafe_allow_html=True)
   st.header(f'{selected["tag"]} — {selected["nombre"]}')
   st.write(selected["funcion"])
   for label,key in [("Categoría","categoria"),("Variable","variable"),("Principio de funcionamiento","principio"),("Tipo de señal","salida"),("Alimentación","alimentacion"),("Rango / dato técnico","rango"),("Dirección o canal","direccion"),("Interfaz requerida","interfaz"),("Conexión y precauciones","conexion"),("Dato pendiente de confirmar","observaciones")]: st.markdown(f'**{label}:** {selected[key]}')
 else: st.info("No se encontraron componentes con esos filtros.")
with t3:
 st.subheader("Tabla general de asignación I/O")
 rows=[{"TAG":d["tag"],"Componente":d["nombre"],"Categoría":d["categoria"],"Señal":d["senal"],"Dirección / canal":d["direccion"],"Interfaz":d["interfaz"]} for d in devices]
 df=pd.DataFrame(rows); st.dataframe(df,use_container_width=True,hide_index=True)
 st.download_button("⬇️ Descargar tabla I/O CSV",df.to_csv(index=False).encode("utf-8-sig"),"tabla_IO_GP08.csv","text/csv")
 st.caption("Las direcciones son ejemplos académicos. Deben validarse con la CPU, módulos y configuración real en TIA Portal. La dirección HSC se asigna al configurar la función de conteo rápido.")
with t4:
 st.subheader("Seguridad del proceso")
 for title,body in [("Calentamiento sin agua","Interbloqueo por nivel mínimo y protección térmica independiente."),("Sobretemperatura","Termostato limitador independiente y corte de potencia."),("Choque eléctrico","Puesta a tierra y protecciones dimensionadas por personal competente."),("Falta de circulación","Deshabilitar calentador si no se confirma caudal/circulación."),("Quemaduras","Aislamiento térmico y señalización."),("Sobrepresión","Tanque y accesorios adecuados a las condiciones de diseño.")]:
  with st.expander(title): st.write(body)
 st.subheader("Referencias técnicas")
 st.markdown("- [Siemens SITRANS Probe LU240](https://www.siemens.com/es-es/products/sitrans/probe-lu240/)\n- [Manual Siemens S7-1200](https://docs.tia.siemens.cloud/r/simatic_s7_1200_manual_collection_enus_20)\n- [ifm SM6000](https://www.ifm.com/)\n- Consultar la hoja de datos del fabricante para cada referencia definitiva de PT100, flotador, calentador, bomba, electroválvula, módulos y protecciones.")
 st.info("Aplicación educativa. No se comunica con un PLC físico ni acciona maquinaria. Los modelos y direcciones marcados como referenciales deben verificarse.")
st.divider(); st.caption("GP08 · Explorador interactivo de arquitectura I/O · Streamlit")
