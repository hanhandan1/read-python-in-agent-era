from concurrent.futures import ThreadPoolExecutor
titles = [" contents", "preface ", " index "]
with ThreadPoolExecutor(max_workers=2) as pool:
    results = pool.map(str.lstrip, titles)
    print(list(results))
