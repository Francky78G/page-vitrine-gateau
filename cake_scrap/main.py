from bs4 import BeautifulSoup
# parser signifie parcourir le code html
# soup contient tout le code html c est comme body



# lecture des donnees html
f = open('recette.html', 'r')
html_content = f.read()
f.close()
soup = BeautifulSoup(html_content, 'html.parser')


# ici on recupere le titre en h1
titre_h1 = soup.find("h1").string
description = soup.find("p", class_='description')

print(titre_h1)
# le .text permet de recuperer le contenu
print(description.text)

# le src de l image avec lien cliquable
div_info = soup.find("div", class_="info")
img_info = div_info.find("img", class_="info")["src"]
print(img_info)


# le src de l image sans lien cliquable
img_info1 = div_info.find("img")
print("le src de l image est : ", img_info1["src"])