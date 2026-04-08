# 🏗️ RS.COMPACT

O **RS.COMPACT** é uma aplicação desktop desenvolvida para automatizar a **geração de relatórios técnicos de engenharia civil**, com foco em **correção de irregularidades em obras**.

A solução centraliza documentos, imagens e dados operacionais em um único fluxo, gerando relatórios padronizados de forma rápida e confiável.

---

## 📌 Problema

No contexto de obras, especialmente em operações como:

- Correção de irregularidades  
- Execução de redes e ramais  
- Consolidação de evidências  

é comum enfrentar:

- Informações dispersas (WhatsApp, rede, arquivos locais)
- Retrabalho manual na montagem de relatórios
- Falta de padronização
- Perda de tempo operacional

---

## 💡 Solução

O RS.COMPACT resolve esse problema através de:

✔ Interface simples para entrada de dados  
✔ Upload unificado de arquivos (RDO, As Built, fotos)  
✔ Geração automática de relatório em PDF  
✔ Consolidação de múltiplas fontes em um único documento  

---

## ⚙️ Funcionalidades

### 🧾 Entrada de Dados
- Informações da obra (endereço, ordem, nota)
- Programa de execução (ex: irregularidade, setorização, etc.)
- Dados técnicos adicionais (condicionais por tipo de obra)

### 📂 Upload Inteligente
- RDO (PDF)
- As Built / Croqui (PDF)
- Fotos de execução
- Fotos de recomposição

✔ Suporte a:
- Drag and Drop
- Seleção via explorador de arquivos

---

### 📄 Geração de Relatório

O sistema gera automaticamente um PDF contendo:

1. Capa padronizada  
2. Dados gerais da obra  
3. RDO anexado  
4. As Built / Croquis  
5. Fotos organizadas (centralizadas e escaladas)  

---

## 🧠 Lógica Técnica

- Validação automática de formatos (PDF / imagens)
- Estrutura dinâmica de campos com base no tipo de programa
- Processamento de múltiplos arquivos
- Geração de páginas PDF com escala proporcional de imagens
- Merge de documentos em sequência lógica

---

## 🛠️ Tecnologias Utilizadas

- **Python**
- **Tkinter** → Interface gráfica
- **TkinterDnD2** → Drag and Drop
- **ReportLab** → Geração de PDF
- **PyPDF** → Manipulação e merge de PDFs

---

## 🖥️ Interface

- Aplicação desktop leve
- Foco em produtividade operacional
- Fluxo simples e direto para equipes de campo/administrativo

---

## 🔒 Aviso de Uso

Este software é de uso **restrito e controlado**, destinado exclusivamente a usuários autorizados.

Seu acesso, utilização, reprodução ou distribuição sem autorização prévia é estritamente proibido.

O uso indevido desta aplicação pode resultar em medidas administrativas e/ou legais, conforme as políticas da organização responsável.

Ao utilizar este sistema, o usuário declara estar ciente e de acordo com estes termos.

## 🚀 Como Executar

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/rs-compact.git

# Acesse a pasta
cd rs-compact

# Instale dependências
pip install -r requirements.txt

# Execute
python app.py