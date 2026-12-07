links = ["/home", "/about", "/careers", "/blog", "/contact"]
status_codes = [200, 404, 200, 500, 200]

broken_links = []

for link , status in zip(links , status_codes):
    if status != 200:
        broken_links.append(link)
print(f"Broken links: {broken_links}")
print(f"Broken: {len(broken_links)} of {len(links)}")




