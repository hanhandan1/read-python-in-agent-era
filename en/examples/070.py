import sys
import json as first
import json as second
print(first is second)
print(first is sys.modules["json"])
