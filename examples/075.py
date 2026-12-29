import logging
from io import StringIO
out = StringIO()
log = logging.Logger("reader", level=logging.INFO)
sink = logging.StreamHandler(out)
sink.setLevel(logging.WARNING)
sink.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
log.addHandler(sink)
log.info("开始")
log.warning("缺少页码")
print(out.getvalue().strip())
