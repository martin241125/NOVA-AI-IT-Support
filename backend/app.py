from openai import OpenAI
from config import OPENAI_API_KEY
from prompts import SYSTEM_PROMPT
from memoria import cargar_historial, guardar_historial
from tickets_data.tickets import buscar_ticket_por_email


client = OpenAI(api_key=OPENAI_API_KEY)


tools = [
    {
        "type": "function",
        "name": "buscar_tickets_por_email",
        "description": "Busca todos los tickets asociados a un usuario mediante su email.",
        "parameters": {
            "type": "object",
            "properties": {
                "email": {
                    "type": "string",
                    "description": "Email del usuario"
                }
            },
            "required": ["email"]
        }
    }
]


email = input("NOVA: ¿Cuál es tu email?")

historial = cargar_historial(email)


while True:

    mensaje = input("Usuario: ")

    if mensaje.lower() == "salir":
        print("¡Hasta luego!")
        break

    historial.append(
        {
            "role": "user",
            "content": mensaje
        }
    )

    respuesta = client.responses.create(
        model="gpt-4.1-mini",
        instructions=SYSTEM_PROMPT,
        input=historial,
        tools=tools
    )

    tool_outputs = []

    for item in respuesta.output:

        if item.type == "function_call":

            print(item.name)

            resultado = buscar_ticket_por_email(email)

            print(resultado)

            tool_outputs.append(
                {
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": str(resultado)
                }
            )

    if tool_outputs:
      respuesta = client.responses.create(
        model="gpt-4.1-mini",
        instructions=SYSTEM_PROMPT,
        input=historial + list(respuesta.output) + tool_outputs,
        tools=tools
    )


    print(tool_outputs)

    guardar_historial(email, historial)

    print("NOVA:", respuesta.output_text)