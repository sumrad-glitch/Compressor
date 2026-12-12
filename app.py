import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Compressor Control Trainer", layout="wide")
st.title("Compressor Platform Control Simulator")

choke = st.sidebar.slider("Choke Valve Opening (%)",10,100,70)
compressor_speed = st.sidebar.slider("Compressor Speed (RPM)",5000,12000,8500)
export_pressure = st.sidebar.slider("Export Pressure (barg)",50,120,80)
reservoir_pressure = st.sidebar.slider("Reservoir Pressure (barg)",100,300,180)

inlet_flow = (choke/100)*np.sqrt(max(reservoir_pressure-10,1))*4
compressor_flow = (compressor_speed/10000)*np.sqrt(100/export_pressure)*45
suction_pressure = max(3, 8 + (inlet_flow-compressor_flow)*0.15)
discharge_pressure = export_pressure + 5
surge_flow = 15 + 0.3*export_pressure
surge_margin = max(-20,min(100,((compressor_flow-surge_flow)/compressor_flow)*100))
recycle_opening = min(100,(10-surge_margin)*5) if surge_margin < 10 else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric('Suction Pressure', f'{suction_pressure:.1f} barg')
c2.metric('Discharge Pressure', f'{discharge_pressure:.1f} barg')
c3.metric('Compressor Flow', f'{compressor_flow:.1f} MMSCFD')
c4.metric('Surge Margin', f'{surge_margin:.1f} %')

st.write(f'Anti-Surge Valve Opening: {recycle_opening:.1f}%')

time=np.arange(60)
fig=go.Figure()
fig.add_trace(go.Scatter(x=time,y=compressor_flow+2*np.sin(time/5),name='Flow'))
fig.add_trace(go.Scatter(x=time,y=suction_pressure+0.3*np.sin(time/7),name='Suction Pressure'))
st.plotly_chart(fig,use_container_width=True)
