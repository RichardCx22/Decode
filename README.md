# 🧩 Secret Message Extractor

Este projeto em Python extrai dados de uma tabela HTML hospedada na web e reconstrói uma mensagem secreta em formato de grade (grid), exibindo-a no terminal.

## 🚀 Funcionalidades

- Faz requisição HTTP para buscar uma página HTML  
- Analisa tabelas usando `HTMLParser`  
- Extrai coordenadas `(x, y)` e caracteres  
- Reconstrói uma mensagem visual em forma de grid  
- Exibe o resultado diretamente no console  

---

## 📦 Tecnologias utilizadas

- Python 3  
- `html.parser` (nativo)  
- `urllib.request` (nativo)  

---

## 📁 Estrutura do Projeto


.
├── main.py
└── README.md


---

## ▶️ Como executar

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/secret-message-extractor.git
cd secret-message-extractor
Execute o script:
python main.py
🔗 Exemplo de uso

O script já vem com uma URL de exemplo:

example_url = (
    "https://docs.google.com/document/d/e/..."
)

Você pode substituir por qualquer URL que contenha uma tabela com o seguinte formato:

x-coordinate	character	y-coordinate
0	H	0
1	i	0
🧠 Como funciona
A função _fetch_html faz a requisição da página
_TableParser percorre o HTML e extrai os dados da tabela
_extract_points transforma os dados em coordenadas e caracteres
print_secret_message monta uma matriz (grid) e imprime a mensagem
🖼️ Saída esperada

O programa imprime algo como:

HELLO
WORLD

(Dependendo dos dados da tabela)

⚙️ Requisitos
Python 3.7 ou superior
✏️ Possíveis melhorias
Suporte a múltiplas tabelas
Interface gráfica (GUI)
Exportação para arquivo .txt
Tratamento de erros mais robusto
📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar.# Decode
