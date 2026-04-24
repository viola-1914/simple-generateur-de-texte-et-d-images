# formes.py

def generer_svg(forme):
    """
    Retourne le code SVG correspondant à la forme demandée.
    Plus besoin de turtle ni de tkinter : c'est juste du texte.
    """
    if forme == "cercle":
        return _svg_cercle()
    elif forme == "carre":
        return _svg_carre()
    elif forme == "tomate":
        return _svg_tomate()
    elif forme == "banane":
        return _svg_banane()
    else:
        return _svg_inconnu(forme)


def _svg_cercle():
    return '''
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
      <circle cx="150" cy="140" r="100" fill="#457B9D" stroke="#1D3557" stroke-width="3"/>
      <text x="150" y="280" text-anchor="middle" font-family="Arial"
            font-size="18" font-weight="bold" fill="#1D3557">Cercle</text>
    </svg>
    '''


def _svg_carre():
    return '''
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
      <rect x="50" y="40" width="200" height="200" fill="#2A9D8F" stroke="#1D3557" stroke-width="3"/>
      <text x="150" y="280" text-anchor="middle" font-family="Arial"
            font-size="18" font-weight="bold" fill="#1D3557">Carré</text>
    </svg>
    '''


def _svg_tomate():
    return '''
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
      <!-- corps rouge -->
      <circle cx="150" cy="160" r="90" fill="#E63946" stroke="#A4161A" stroke-width="3"/>
      <!-- reflet -->
      <ellipse cx="120" cy="130" rx="18" ry="10" fill="#FFB4A2" opacity="0.6"/>
      <!-- feuilles vertes -->
      <ellipse cx="150" cy="70" rx="10" ry="22" fill="#2D6A4F"/>
      <ellipse cx="125" cy="78" rx="20" ry="10" fill="#2D6A4F" transform="rotate(-30 125 78)"/>
      <ellipse cx="175" cy="78" rx="20" ry="10" fill="#2D6A4F" transform="rotate(30 175 78)"/>
      <!-- tige -->
      <rect x="146" y="50" width="8" height="20" fill="#52796F"/>
      <text x="150" y="285" text-anchor="middle" font-family="Arial"
            font-size="18" font-weight="bold" fill="#A4161A">Tomate</text>
    </svg>
    '''


def _svg_banane():
    return '''
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
      <path d="M 60 200 Q 80 60 240 90 Q 250 110 235 125
               Q 120 115 85 210 Q 75 215 60 200 Z"
            fill="#FFD166" stroke="#B07D00" stroke-width="3"/>
      <!-- petite pointe -->
      <path d="M 232 88 L 248 78 L 242 95 Z" fill="#6B4226"/>
      <text x="150" y="280" text-anchor="middle" font-family="Arial"
            font-size="18" font-weight="bold" fill="#B07D00">Banane</text>
    </svg>
    '''


def _svg_inconnu(forme):
    return f'''
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
      <text x="150" y="150" text-anchor="middle" font-family="Arial"
            font-size="16" fill="#666">Forme inconnue : {forme}</text>
    </svg>
    '''