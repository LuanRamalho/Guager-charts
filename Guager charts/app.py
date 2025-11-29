import plotly.graph_objects as go
import numpy as np # Adicionando numpy para exemplo de valor aleatório, mas não estritamente necessário

# --- Código para criar o gráfico de medidor (Gauge Chart) ---

# Exemplo de valor: você pode substituir np.random.randint(0, 101) por um valor fixo (ex: 65)
valor_atual = 82 

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=valor_atual,
    title={'text': "Speed"},
    gauge={
        'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
        'bar': {'color': "darkblue"},
        'steps': [
            {'range': [0, 50], 'color': "lightgray"},
            {'range': [50, 100], 'color': "gray"}
        ],
        'threshold': {
            'line': {'color': "red", 'width': 4},
            'thickness': 0.75,
            'value': 80 # O indicador de limite está em 80
        }
    }
))

# --- Código para gerar o arquivo HTML ---

# O método write_html() salva o gráfico como um arquivo HTML interativo
nome_arquivo = "gauge_chart_speed.html"

fig.write_html(nome_arquivo)

print(f"✅ O gráfico foi salvo em '{nome_arquivo}'")

# Se quiser visualizar diretamente (como no código original), pode usar:
# fig.show()