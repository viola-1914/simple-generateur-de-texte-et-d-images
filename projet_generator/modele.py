# modele.py
import numpy as np

texte = """
le peuple résiste sous les bombes et la mort
les enfants pleurent sous les ruines de la ville
la guerre consume les rêves du peuple
les mères cherchent leurs enfants dans les rues
le silence après les bombes est encore plus lourd
les soldats tombent loin de leurs familles
la résistance du peuple est inébranlable
les ruines témoignent de la folie des hommes
chaque bombe efface une page de l'histoire
les frontières sont tracées dans le sang
la résistance du peuple est inébranlable
les ruines témoignent de la folie des hommes
chaque bombe efface une page de l'histoire
les frontières sont tracées dans le sang
"""

# --- Tokenisation ---
mots             = texte.lower().split()
vocabulaire      = sorted(set(mots))
mot_vers_id      = {mot: i for i, mot in enumerate(vocabulaire)}
id_vers_mot      = {i: mot for i, mot in enumerate(vocabulaire)}
texte_encode     = [mot_vers_id[mot] for mot in mots]

# --- Dimensions ---
taille_vocabulaire = len(vocabulaire)
taille_cachee      = 64
taille_embedding   = 16

# --- Initialisation des poids ---
np.random.seed(42)
embedding = np.random.randn(taille_vocabulaire, taille_embedding) * 0.01
W1        = np.random.randn(taille_embedding, taille_cachee) * 0.01
b1        = np.zeros(taille_cachee)
W2        = np.random.randn(taille_cachee, taille_vocabulaire) * 0.01
b2        = np.zeros(taille_vocabulaire)

# --- Fonctions ---
def tanh(x):
    return np.tanh(x)

def softmax(x):
    exp_x = np.exp(x - np.max(x))
    return exp_x / exp_x.sum()

def forward(mot_id):
    x  = embedding[mot_id]
    z1 = np.dot(x, W1) + b1
    a1 = tanh(z1)
    z2 = np.dot(a1, W2) + b2
    a2 = softmax(z2)
    return x, a1, a2

def loss(proba, mot_cible_id):
    return -np.log(proba[mot_cible_id] + 1e-9)

def backward(mot_id, mot_cible_id, x, a1, proba, lr=0.01):
    global embedding, W1, b1, W2, b2
    dz2               = proba.copy()
    dz2[mot_cible_id] -= 1
    dW2               = np.outer(a1, dz2)
    db2               = dz2
    da1               = np.dot(W2, dz2)
    dz1               = da1 * (1 - a1**2)
    dW1               = np.outer(x, dz1)
    db1               = dz1
    demb              = np.dot(W1, dz1)
    W2               -= lr * dW2
    b2               -= lr * db2
    W1               -= lr * dW1
    b1               -= lr * db1
    embedding[mot_id] -= lr * demb

def entrainer(nb_epochs=1000, lr=0.01):
    X = texte_encode[:-1]
    Y = texte_encode[1:]
    print("Entraînement en cours...")
    for epoch in range(nb_epochs):
        perte_totale = 0
        for i in range(len(X)):
            x, a1, proba  = forward(X[i])
            perte_totale += loss(proba, Y[i])
            backward(X[i], Y[i], x, a1, proba, lr)
        if epoch % 100 == 0:
            print(f"Epoch {epoch:4d} | Perte : {perte_totale/len(X):.4f}")
    print("Entraînement terminé !")

def generer_texte(mot_debut, nb_mots=20, temperature=1.0):
    if mot_debut not in mot_vers_id:
        return f"Le mot '{mot_debut}' n'est pas dans le vocabulaire."
    mot_actuel    = mot_debut
    texte_genere  = [mot_actuel]
    for _ in range(nb_mots - 1):
        mot_id            = mot_vers_id[mot_actuel]
        x, a1, proba      = forward(mot_id)
        proba             = np.exp(np.log(proba + 1e-9) / temperature)
        proba             = proba / proba.sum()
        mot_suivant_id    = np.random.choice(len(vocabulaire), p=proba)
        mot_actuel        = id_vers_mot[mot_suivant_id]
        texte_genere.append(mot_actuel)
    return " ".join(texte_genere)

# On entraîne au démarrage du serveur
entrainer(nb_epochs=1000, lr=0.01)