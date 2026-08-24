tickets = [
    {
        "numero": "INC001245",
        "usuario": "jose@sony.com",
        "descripcion": "No puedo imprimir",
        "estado": "abierto"
    },
    {
        "numero": "INC001246",
        "usuario": "maria@sony.com",
        "descripcion": "Outlook no abre",
        "estado": "cerrado"
    }
]




def buscar_ticket_por_email(email):
    tickets_encontrados = []

    for ticket in tickets:
        if ticket["usuario"] == email:
            tickets_encontrados.append(ticket)
            
    return tickets_encontrados

def buscar_ticket(numero):
    for ticket in tickets:
        if ticket["numero"] == numero:
            return ticket

    return None