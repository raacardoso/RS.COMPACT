from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader, PdfWriter
import io
from reportlab.lib.utils import ImageReader

def gerar_relatorio(dados):

    largura, altura = A4

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)

    # =========================
    # CABEÇALHO + CAPA
    # =========================
    c.drawImage(
        "cabecalho.jpeg",
        0,
        altura - 120,
        width=largura,
        height=120,
        preserveAspectRatio=True,
        mask='auto'
    )

    c.setFont("Helvetica-Bold", 22)
    c.drawCentredString(largura / 2, altura - 300, "REPARO DE REDES")

    endereco = f'{dados.get("endereco","")} {dados.get("numero","")}'
    c.setFont("Helvetica", 14)
    c.drawCentredString(largura / 2, altura - 400, endereco)

    texto = [
        "Elaborado por:",
        "Ramon Cardoso Sancha",
        "ramon.sancha@cicloud.com.br",
        "Informação do colaborador",
        "Setor"
    ]

    y = altura - 450
    c.setFont("Helvetica", 11)

    for linha in texto:
        c.drawCentredString(largura / 2, y, linha)
        y -= 15

    c.showPage()

    # =========================
    # DADOS GERAIS
    # =========================
    c.setFont("Helvetica-Bold", 16)
    c.drawString(80, altura - 200, "Dados Gerais")

    campos = [
        ("Programa:", dados.get("programa", "")),
        ("Endereço:", dados.get("endereco", "")),
        ("Número:", dados.get("numero", "")),
        ("Ordem:", dados.get("ordem", "")),
        ("Nota:", dados.get("nota", "")),
    ]

    # REGRA DE NEGÓCIO
    programa = dados.get("programa", "").strip().upper()

    if programa == "CORTE DE RAMAL INATIVO":
        campos.extend([
            ("ID:", dados.get("id", "")),
            ("Diâmetro do Ramal:", dados.get("diametro_ramal", "")),
            ("Pressão da Rede:", dados.get("pressao_rede", "")),
    ])


    # CAMPOS FINAIS
    campos.extend([
        ("Lecom de Cadastro:", dados.get("lecom_cad", "")),
        ("Engenheiro:", dados.get("engenheiro", "")),
        ("Observações:", dados.get("observacao", "")),
    ])

    y = altura - 230

    for campo, valor in campos:
        c.setFont("Helvetica-Bold", 12)
        c.drawString(80, y, campo)

        c.setFont("Helvetica", 12)
        c.drawString(250, y, str(valor))

        y -= 22

    c.showPage()
    c.save()

    buffer.seek(0)

    writer = PdfWriter()
    base = PdfReader(buffer)

    for p in base.pages:
        writer.add_page(p)

    # =========================
    # RDO
    # =========================
    if dados.get("rdo"):
        rdo = PdfReader(dados["rdo"])
        for p in rdo.pages:
            writer.add_page(p)

    # =========================
    # AS BUILT / CROQUI
    # =========================
    for arquivo in dados.get("abc", []):
        leitor_pdf = PdfReader(arquivo)
        for pagina in leitor_pdf.pages:
            writer.add_page(pagina)

    # =========================
    # FUNÇÃO PADRÃO PARA FOTOS
    # =========================
    def adicionar_imagem(foto):
        packet = io.BytesIO()
        c_img = canvas.Canvas(packet, pagesize=A4)

        img = ImageReader(foto)
        img_width, img_height = img.getSize()

        max_width = 450
        scale = max_width / img_width

        new_width = img_width * scale
        new_height = img_height * scale

        x = (largura - new_width) / 2
        y = (altura - new_height) / 2

        c_img.drawImage(img, x, y, width=new_width, height=new_height)

        c_img.save()
        packet.seek(0)

        nova = PdfReader(packet)
        writer.add_page(nova.pages[0])

    # =========================
    # FOTOS EXECUÇÃO
    # =========================
    for foto in dados.get("fotos", []):
        adicionar_imagem(foto)

    # =========================
    # FOTOS RECOMPOSIÇÃO
    # =========================
    for foto in dados.get("fotos_pav", []):
        adicionar_imagem(foto)

    # =========================
    # SALVAMENTO
    # =========================
    nome_arquivo = f"{dados.get('endereco','')}_{dados.get('numero','')}_FINAL.pdf"

    with open(nome_arquivo, "wb") as f:
        writer.write(f)