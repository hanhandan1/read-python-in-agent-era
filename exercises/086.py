from concurrent.futures import ThreadPoolExecutor
titles = [" 目录", "前言 ", " 索引 "]
with ThreadPoolExecutor(max_workers=2) as pool:
    results = pool.map(str.lstrip, titles)
    print(list(results))
