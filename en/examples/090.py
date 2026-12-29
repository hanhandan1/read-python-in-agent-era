from queue import Queue
inbox = Queue(maxsize=3)
for page in [8, 2, 5]:
    inbox.put_nowait(page)
current = inbox.get_nowait()
print(current, inbox.qsize())
inbox.task_done()
