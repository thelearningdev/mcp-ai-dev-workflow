import urllib.request
import re, sys

url = 'https://datatalks.club/'
try:
    response = urllib.request.urlopen(url)
    html = response.read().decode('utf-8', errors='ignore')
except Exception as e:
    print(f'Error fetching URL: {e}', file=sys.stderr)
    sys.exit(1)
# Use regex to find whole word 'data', case-insensitive
matches = re.findall(r'\bdata\b', html, flags=re.IGNORECASE)
print(len(matches))
