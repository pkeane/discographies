# Saved web page -> plain text. usage: python3 -I text.py page.html
import re, html, sys
t = open(sys.argv[1], errors='ignore').read()
t = re.sub(r'<(script|style).*?</\1>', '', t, flags=re.S)
t = re.sub(r'<br ?/?>|</p>|</div>|</tr>', '\n', t)
print(re.sub(r'\n\s*\n+', '\n', html.unescape(re.sub(r'<[^>]+>', '', t))))
