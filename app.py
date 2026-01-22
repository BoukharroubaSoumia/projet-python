import os
from data import site_title, author, pages

os.makedirs("site", exist_ok=True)

style = """
body {
    font-family: Arial;
    margin: 40px;
}
"""

with open("site/style.css", "w", encoding="utf-8") as f:
    f.write(style)

for filename, content in pages.items():
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{site_title}</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        {content}
        <hr>
        <small>© {author}</small>
    </body>
    </html>
    """

    with open(f"site/{filename}", "w", encoding="utf-8") as f:
        f.write(html)

print("✅ Site généré avec succès !")
