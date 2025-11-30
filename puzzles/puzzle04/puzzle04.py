import re

def ler_texto(nome_arquivo):
    """Lê o conteúdo de um arquivo de texto e retorna como string."""
    with open(nome_arquivo, 'r', encoding='utf-8') as file:
        return file.read()

def resolver_regex(texto):
    """Aplica diversas expressões regulares ao texto fornecido."""
    regexes = {
        # Simples
        "Telefones (XX) XXXX-XXXX": r"\(\d{2}\) \d{4}-\d{4}",
        "Telefones XX XXXX-XXXX": r"\b\d{2} \d{4}-\d{4}\b",
        "Palavras com Maiúscula": r"\b[A-ZÀ-Ý][a-zà-ÿ]*\b|\b[A-Z]{2,}\b",
        "Palavras Maiúscula até 5 Letras": r"\b[A-ZÀ-Ý][a-zà-ÿ]{0,4}\b|\b[A-Z]{2,5}\b",

        # Médio
        "Datas (dd/mm/aaaa)": r"\b\d{2}/\d{2}/\d{4}\b",
        "Datas (dd-mm-aaaa ou dd/mm/aaaa)": r"\b\d{2}[-/]\d{2}[-/]\d{4}\b",
        "E-mails": r"\b[\w.-]+@[\w.-]+\.[a-z]{2,}\b",
        "E-mails .com.br": r"\b[\w.-]+@[\w.-]+\.com\.br\b",
        "Valores monetários (R$ XXXX,XX)": r"R\$ \d{1,3}(?:\.\d{3})*,\d{2}",
        "Valores com ou sem vírgula": r"R\$ \d{1,3}(?:\.\d{3})*(?:,\d{2})?",

        # Difícil
        "CPFs (XXX.XXX.XXX-XX)": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
        "CPFs (com e sem pontos)": r"\b(?:\d{3}\.){2}\d{3}-\d{2}|\b\d{11}\b",
        "Horários (HH:MM AM/PM)": r"\b\d{2}:\d{2} (?:AM|PM)\b",
        "Horários (com ou sem AM/PM)": r"\b\d{2}:\d{2}(?: (?:AM|PM))?\b",
        "URLs simples": r"\b(?:https?://|www\.)[\w.-]+\.[a-z]{2,}\b",
        "URLs com subdomínios/caminhos": r"\b(?:https?://|www\.)[\w.-]+\.[a-z]{2,}(?:/[\w./-]*)?\b",
    }

    resultados = {}
    for descricao, regex in regexes.items():
        resultados[descricao] = re.findall(regex, texto)
    return resultados

if __name__ == "__main__":
    texto = ler_texto('texto1.txt')

    resultados = resolver_regex(texto)

    for descricao, resultado in resultados.items():
        print(f"\n{descricao}:")
        for item in resultado:
            print(f"- {item}")
