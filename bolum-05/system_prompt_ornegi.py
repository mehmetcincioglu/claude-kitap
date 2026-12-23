import anthropic

client = anthropic.Anthropic()   # anahtarı ANTHROPIC_API_KEY ortam değişkeninden okur

mesaj = client.messages.create(
    model="MODEL-ADI",   # güncel adı belgeden alın
    max_tokens=1024,
    system=("Python konusunda uzmanlaşmış, kısa ve "
            "doğru cevap veren bir kodlama asistanısın."),
    messages=[{"role": "user",
               "content": ("Sözlük listesini anahtara göre "
                           "nasıl sıralarım?")}],
)
print(mesaj.content[0].text)
