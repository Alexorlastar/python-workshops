import json
import re
from collections import Counter

PATTERN = re.compile(r'^(\S+) .* "\S+ (\S+) \S+" (\d{3})')
ips, urls, erreurs = Counter(), Counter(), Counter()

with open("access.log", encoding="utf-8") as f:
    for ligne in f:
        m = PATTERN.match(ligne)
        if m:
            ip, url, code = m.group(1), m.group(2), int(m.group(3))
            ips[ip] += 1
            urls[url] += 1
            if code >= 400:
                erreurs[code] += 1

rapport = {
    "top_10_ips": ips.most_common(10),
    "top_10_urls": urls.most_common(10),
    "erreurs_4xx_5xx": dict(erreurs),
}
print(json.dumps(rapport, indent=2, ensure_ascii=False))