import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from relatorio_base import gerar_relatorio

dados = {}

# =========================
# FUNÇÃO UNIFICADA
# =========================
def carregar_arquivos(tipo, source, label):

    caminhos = []

    # =========================
    # TRATAMENTO DO DROP
    # =========================
    if hasattr(source, "data"):

        raw = source.data

        # separa corretamente arquivos com {}
        arquivos = janela.tk.splitlist(raw)

        # remove possíveis chaves {}
        caminhos = [f.strip("{}") for f in arquivos]

    # =========================
    # FILEDIALOG
    # =========================
    elif isinstance(source, (list, tuple)):
        caminhos = list(source)

    elif isinstance(source, str):
        caminhos = [source]

    # =========================
    # VALIDAÇÃO
    # =========================
    if not caminhos:
        label.config(text="Nenhum arquivo detectado")
        return

    # DEBUG (opcional – pode remover depois)
    print("Arquivos recebidos:", caminhos)

    # =========================
    # FILTRO
    # =========================
    if tipo in ["rdo", "abc"]:
        caminhos = [f for f in caminhos if f.lower().endswith(".pdf")]
    else:
        caminhos = [f for f in caminhos if f.lower().endswith((".jpg", ".jpeg", ".png", ".jpe"))]

    if not caminhos:
        label.config(text="Formato inválido")
        return

    # =========================
    # ARMAZENAMENTO
    # =========================
    if tipo == "rdo":
        dados["rdo"] = caminhos[0]
        label.config(text="RDO carregado")

    else:
        dados[tipo] = caminhos
        label.config(text=f"{len(caminhos)} arquivos carregados")

# =========================
# BOTÕES (filedialog)
# =========================
def selecionar_rdo():
    caminho = filedialog.askopenfilename(filetypes=[("PDF", "*.pdf")])
    carregar_arquivos("rdo", caminho, label_rdo)

def selecionar_abc():
    caminhos = filedialog.askopenfilenames(filetypes=[("PDF", "*.pdf")])
    carregar_arquivos("abc", caminhos, label_abc)

def selecionar_fotos():
    caminhos = filedialog.askopenfilenames(filetypes=[("Images", "*.jpg *.png *.jpeg")])
    carregar_arquivos("fotos", caminhos, label_fotos)

def selecionar_fotos_pav():
    caminhos = filedialog.askopenfilenames(filetypes=[("Images", "*.jpg *.png *.jpeg")])
    carregar_arquivos("fotos_pav", caminhos, label_fotos_pav)

# =========================
# CONTROLE DINÂMICO
# =========================
def atualizar_campos(event=None):

    programa = combo_programa.get()
    frame_rede.pack_forget()

    if programa == "CORTE DE RAMAL INATIVO":
        frame_rede.pack(pady=10)

# =========================
# GERAR RELATÓRIO
# =========================
def gerar():

    dados["programa"] = combo_programa.get()
    dados["endereco"] = entry_endereco.get()
    dados["numero"] = entry_numero.get()
    dados["ordem"] = entry_ordem.get()
    dados["nota"] = entry_nota.get()
    dados["lecom_cad"] = entry_lecom.get()
    dados["engenheiro"] = combo_engenheiro.get()
    dados["observacao"] = entry_observacao.get()

    dados["id"] = entry_id.get()
    dados["diametro_ramal"] = entry_diametro_ramal.get()
    dados["pressao_rede"] = entry_pressao_rede.get()

    try:
        gerar_relatorio(dados)
        messagebox.showinfo("Sucesso", "Relatório gerado com sucesso")
    except Exception as e:
        messagebox.showerror("Erro", str(e))

# =========================
# INTERFACE
# =========================
janela = TkinterDnD.Tk()
janela.title("Gerador de Relatório Ramon.Sancha")
janela.geometry("600x850")

# PROGRAMA
tk.Label(janela, text="Programa").pack()

programas = [
    "IRREGULARIDADE",
    "SETORIZAÇÃO",
    "CORTE DE RAMAL INATIVO",
    "APOIO & EMERGÊNCIA", 
    "REMANEJAMENTO DE REDE & RAMAL",
    "RENOVAÇÃO DE REDE & RAMAL",
    "OBRAS ESPECIAIS",
    "RRE",
    "OUTROS"
]

combo_programa = ttk.Combobox(janela, values=programas, width=37, state="readonly")
combo_programa.pack()
combo_programa.current(0)
combo_programa.bind("<<ComboboxSelected>>", atualizar_campos)

# CAMPOS FIXOS
tk.Label(janela,text="Endereço").pack()
entry_endereco = tk.Entry(janela,width=40)
entry_endereco.pack()

tk.Label(janela,text="Número").pack()
entry_numero = tk.Entry(janela,width=20)
entry_numero.pack()

tk.Label(janela,text="Ordem").pack()
entry_ordem = tk.Entry(janela,width=20)
entry_ordem.pack()

tk.Label(janela,text="Nota").pack()
entry_nota = tk.Entry(janela,width=20)
entry_nota.pack()

tk.Label(janela,text="Lecom de Cadastro").pack()
entry_lecom = tk.Entry(janela,width=20)
entry_lecom.pack()

# FRAME DINÂMICO
frame_rede = tk.Frame(janela)

tk.Label(frame_rede,text="ID").pack()
entry_id = tk.Entry(frame_rede,width=20)
entry_id.pack()

tk.Label(frame_rede,text="Diâmetro do Ramal").pack()
entry_diametro_ramal = tk.Entry(frame_rede,width=20)
entry_diametro_ramal.pack()

tk.Label(frame_rede,text="Pressão da Rede").pack()
entry_pressao_rede = tk.Entry(frame_rede,width=20)
entry_pressao_rede.pack()

# ENGENHEIRO
tk.Label(janela, text="Engenheiro").pack()

engenheiros = [
    "Nome_Engenheiro_1 - CREA 0000000000",
    "Nome_Engenheiro_2 - CREA 00000000000"
]

combo_engenheiro = ttk.Combobox(janela, values=engenheiros, width=37, state="readonly")
combo_engenheiro.pack()
combo_engenheiro.current(0)

# OBS
tk.Label(janela,text="Observações").pack()
entry_observacao = tk.Entry(janela,width=40)
entry_observacao.pack()

# =========================
# ÁREAS DRAG + BOTÃO
# =========================

# RDO
tk.Button(janela,text="Carregar RDO",command=selecionar_rdo).pack(pady=5)
label_rdo = tk.Label(janela,text="Arraste RDO aqui",bg="lightgray",width=40,height=2)
label_rdo.pack()
label_rdo.drop_target_register(DND_FILES)
label_rdo.dnd_bind("<<Drop>>", lambda e: carregar_arquivos("rdo", e, label_rdo))

# ABC
tk.Button(janela,text="Carregar AS BUILT",command=selecionar_abc).pack(pady=5)
label_abc = tk.Label(janela,text="Arraste AS BUILT aqui",bg="lightgray",width=40,height=2)
label_abc.pack()
label_abc.drop_target_register(DND_FILES)
label_abc.dnd_bind("<<Drop>>", lambda e: carregar_arquivos("abc", e, label_abc))

# FOTOS
tk.Button(janela,text="Selecionar Fotos",command=selecionar_fotos).pack(pady=5)
label_fotos = tk.Label(janela,text="Arraste fotos aqui",bg="lightgray",width=40,height=2)
label_fotos.pack()
label_fotos.drop_target_register(DND_FILES)
label_fotos.dnd_bind("<<Drop>>", lambda e: carregar_arquivos("fotos", e, label_fotos))

# FOTOS PAV
tk.Button(janela,text="Fotos Recomposição",command=selecionar_fotos_pav).pack(pady=5)
label_fotos_pav = tk.Label(janela,text="Arraste fotos pav aqui",bg="lightgray",width=40,height=2)
label_fotos_pav.pack()
label_fotos_pav.drop_target_register(DND_FILES)
label_fotos_pav.dnd_bind("<<Drop>>", lambda e: carregar_arquivos("fotos_pav", e, label_fotos_pav))

# GERAR
tk.Button(janela,text="GERAR RELATÓRIO",command=gerar,bg="green",fg="white").pack(pady=30)

atualizar_campos()
janela.mainloop()