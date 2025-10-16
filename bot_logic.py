import storage, re, datetime

INTENTS = {
    "greeting": ["oi", "olá", "ola", "bom dia", "boa tarde", "boa noite", "hello", "hi"],
    "price": ["preço", "preco", "quanto", "valor", "price"],
    "schedule": ["agendar", "agendamento", "marcar", "horário", "horario", "agenda"],
    "hours": ["horário", "horario", "aberto", "hora"],
    "address": ["endereço", "endereco", "onde", "localização", "localizacao", "address"],
    "thanks": ["obrigado", "valeu", "thanks", "obrigada"]
}

def detect_intent(text):
    txt = text.lower()
    for intent, keywords in INTENTS.items():
        for kw in keywords:
            if kw in txt:
                return intent
    return "unknown"

def process_message(sender, text):
    intent = detect_intent(text)
    now = datetime.datetime.utcnow().isoformat()
    storage.save_message(sender, text, intent, now)

    if intent == "greeting":
        reply = ("Olá! Eu sou o assistente virtual da sua empresa 👋.\n"
                 "Posso ajudar com agendamento, orçamento ou informações gerais. Como posso te ajudar?")
        return reply
    if intent == "price":
        reply = ("Posso enviar informações de preço. Você pode me dizer qual serviço/produto tem interesse?")
        return reply
    if intent == "schedule":
        reply = ("Legal — posso ajudar a agendar. Qual nome e qual data/horário prefere?")
        return reply
    if intent == "hours":
        reply = ("Nosso horário de atendimento é de segunda a sexta, das 9h às 18h. Quer agendar?")
        return reply
    if intent == "address":
        reply = ("Claro! Nosso endereço principal está cadastrado no perfil da empresa. Deseja que eu envie o endereço completo?")
        return reply
    if intent == "thanks":
        return "Por nada! Se precisar de algo, é só chamar."

    phone_match = re.search(r"(\+?\d{10,13})", text)
    if phone_match:
        phone = phone_match.group(1)
        storage.save_lead({"phone": phone, "from": sender, "note": text, "created_at": now})
        return f"Recebi seu telefone ({phone}). Obrigado! Entraremos em contato em breve."

    return ("Desculpe, não entendi exatamente. Você pode reformular ou digitar 'ajuda' para ver opções?")
