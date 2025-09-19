import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider, RadioButtons

populacao_inicial = 1000
anos_iniciais = 10
natalidade_inicial = 2.0  
imigracao_inicial = 1.0   
emigracao_inicial = 0.5   
mortalidade_inicial = 1.5  

fig, ax = plt.subplots(figsize=(8,5))
plt.subplots_adjust(left=0.25, bottom=0.35, right=0.95, top=0.9)
ax.set_title("Estimativa de Crescimento Populacional")
ax.set_xlabel("Ano")
ax.set_ylabel("População")
ax.grid(True)

ax_natalidade = plt.axes([0.25, 0.25, 0.65, 0.03])
ax_imigracao = plt.axes([0.25, 0.20, 0.65, 0.03])
ax_emigracao = plt.axes([0.25, 0.15, 0.65, 0.03])
ax_mortalidade = plt.axes([0.25, 0.10, 0.65, 0.03])
ax_anos = plt.axes([0.25, 0.05, 0.65, 0.03])

slider_natalidade = Slider(ax_natalidade, 'Natalidade (%)', 0, 10, valinit=natalidade_inicial)
slider_imigracao = Slider(ax_imigracao, 'Imigração (%)', 0, 10, valinit=imigracao_inicial)
slider_emigracao = Slider(ax_emigracao, 'Emigração (%)', 0, 10, valinit=emigracao_inicial)
slider_mortalidade = Slider(ax_mortalidade, 'Mortalidade (%)', 0, 10, valinit=mortalidade_inicial)
slider_anos = Slider(ax_anos, 'Anos', 1, 50, valinit=anos_iniciais, valstep=1)

ax_radio = plt.axes([0.025, 0.5, 0.15, 0.15])
radio = RadioButtons(ax_radio, ('Linha', 'Barra'), active=0)

def atualizar(val):
    natalidade = slider_natalidade.val / 100
    imigracao = slider_imigracao.val / 100
    emigracao = slider_emigracao.val / 100
    mortalidade = slider_mortalidade.val / 100
    anos = int(slider_anos.val)

    anos_array = np.arange(1, anos+1)
    populacao = np.zeros(anos)
    populacao[0] = populacao_inicial

    for i in range(1, anos):
        populacao[i] = populacao[i-1] * (1 + natalidade + imigracao - emigracao - mortalidade)
    
    ax.clear()
    ax.set_title("Estimativa de Crescimento Populacional")
    ax.set_xlabel("Ano")
    ax.set_ylabel("População")
    ax.grid(True)

    if radio.value_selected == 'Linha':
        ax.plot(anos_array, populacao, marker='o', linestyle='-', color='blue', label='População')
    else:
        ax.bar(anos_array, populacao, color='skyblue', label='População')

    for i, pop in enumerate(populacao):
        ax.text(anos_array[i], pop + max(populacao)*0.02, f"{int(pop)}", ha='center', fontsize=8)

    ax.legend(loc='upper left')

    fig.canvas.draw_idle()

slider_natalidade.on_changed(atualizar)
slider_imigracao.on_changed(atualizar)
slider_emigracao.on_changed(atualizar)
slider_mortalidade.on_changed(atualizar)
slider_anos.on_changed(atualizar)
radio.on_clicked(atualizar)

atualizar(None)
plt.show()
