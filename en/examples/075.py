import logging
from io import StringIO
out = StringIO()
log = logging.Logger("reader", level=logging.INFO)
sink = logging.StreamHandler(out)
sink.setLevel(logging.WARNING)
sink.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
log.addHandler(sink)
log.info("start")
log.warning("missing page number")
print(out.getvalue().strip())
