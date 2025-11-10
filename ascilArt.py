import requests
from html.parser import HTMLParser

url = "https://docs.google.com/document/d/e/2PACX-1vSHZVsgUa7oCncQUD3UWOTCIIpdDyM2EEHJ5MQnUSSQQ6sd2MX0FGiJaMD3QAzjnPOUNHNmATyc72Ob/pub"
htmlText = requests.get(url).text

data = []

class MyParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = False

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.in_table = True

    def handle_data(self, txt):
        if self.in_table:
            data.append(txt)

    def handle_endtag(self, tag):
        if tag == "table":
            self.in_table = False

parser = MyParser()
parser.feed(htmlText)


data.remove("x-coordinate")
data.remove("Character")
data.remove("y-coordinate")


pts = []
i = 0
while i < len(data):
    x = int(data[i])
    c = data[i+1]
    y = int(data[i+2])
    pts.append((x, y, c))
    i = i + 3


min_x = min(p[0] for p in pts)
max_x = max(p[0] for p in pts)
min_y = min(p[1] for p in pts)
max_y = max(p[1] for p in pts)

w = max_x - min_x + 1
h = max_y - min_y + 1


grid = []
for _ in range(h):
    row = []
    for _ in range(w):
        row.append(' ')
    grid.append(row)


for p in pts:
    x = p[0] 
    y = p[1] 
    ch = p[2]
    grid[y][x] = ch


reversedGrid = grid[::-1]

for row in reversedGrid:
    for ch in row: 
        print(ch, end="")
    print("")


