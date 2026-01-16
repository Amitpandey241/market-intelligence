import hashlib

def deduplicate(records):
    seen, unique = set(), []
    for r in records:
        h = hashlib.md5(r["content"].encode("utf-8")).hexdigest()
        if h not in seen:
            seen.add(h)
            unique.append(r)
    return unique
