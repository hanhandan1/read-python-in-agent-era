rows = [("R1", "公开", "周末可自助还书"), ("R2", "内部", "值班表"), ("R3", "公开", "补卡请到前台")]
scopes = {"公开", "内部"}
catalog = {}
seen = set()
for key, scope, text in rows:
    if key in seen or not text.strip():
        raise ValueError("资料需要复核")
    seen.add(key)
    if scope in scopes:
        catalog[key] = text
print(list(catalog))
