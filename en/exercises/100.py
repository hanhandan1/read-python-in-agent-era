def ask(send, question):
    packet = {"query": question, "limit": 40}
    reply = send(packet)
    return reply["text"].strip()
def fake_send(packet):
    answers = {"which page": " page nine ", "who wrote it": " editors "}
    return {"text": answers.get(packet["query"], "no record")}
print(ask(fake_send, "who wrote it"))
