// src/App.js
import React, { useState, useEffect } from 'react';
import './App.css';

const API = "http://localhost:5000";

function App() {

  // --- États pour la génération de texte ---
  const [mots, setMots]                     = useState([]);
  const [motChoisi, setMotChoisi]           = useState("");
  const [texteGenere, setTexteGenere]       = useState("");
  const [chargementTexte, setChargementTexte] = useState(false);

  // --- États pour la génération de forme ---
  const [formes, setFormes]                 = useState([]);
  const [formeChoisie, setFormeChoisie]     = useState("");
  const [svgForme, setSvgForme]             = useState("");  // contient le code SVG
  const [chargementForme, setChargementForme] = useState(false);

  // --- Erreur globale ---
  const [erreur, setErreur] = useState("");

  // --- Chargement initial : vocabulaire et liste des formes ---
  useEffect(() => {
    // Charger le vocabulaire
    fetch(`${API}/vocabulaire`)
      .then(res => res.json())
      .then(data => {
        setMots(data.mots);
        if (data.mots.length > 0) setMotChoisi(data.mots[0]);
      })
      .catch(() => setErreur("Impossible de contacter le serveur Flask."));

    // Charger les formes disponibles
    fetch(`${API}/formes`)
      .then(res => res.json())
      .then(data => {
        setFormes(data.formes);
        if (data.formes.length > 0) setFormeChoisie(data.formes[0]);
      })
      .catch(() => setErreur("Impossible de charger la liste des formes."));
  }, []);

  // --- Générer du texte ---
  function genererTexte() {
    setChargementTexte(true);
    setTexteGenere("");
    setErreur("");

    fetch(`${API}/generer-texte`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mot: motChoisi, nb_mots: 20, temperature: 1.0 })
    })
      .then(res => res.json())
      .then(data => {
        setTexteGenere(data.texte);
        setChargementTexte(false);
      })
      .catch(() => {
        setErreur("Erreur lors de la génération du texte.");
        setChargementTexte(false);
      });
  }

  // --- Générer une forme (reçoit un SVG) ---
  function genererForme() {
    setChargementForme(true);
    setSvgForme("");
    setErreur("");

    fetch(`${API}/generer-forme`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ forme: formeChoisie })
    })
      .then(res => res.json())
      .then(data => {
        setSvgForme(data.svg);
        setChargementForme(false);
      })
      .catch(() => {
        setErreur("Erreur lors de la génération de la forme.");
        setChargementForme(false);
      });
  }

  // --- Rendu ---
  return (
    <div className="container">

      <h1>Générateur IA — From Scratch</h1>
      <p className="sous-titre">
        Réseau de neurones entraîné sans bibliothèque externe
      </p>

      {/* Message d'erreur global */}
      {erreur && <div className="erreur">{erreur}</div>}

      {/* ---------- Section 1 : Génération de texte ---------- */}
      <div className="section">
        <h2>Générer du texte</h2>

        <label>Choisir un mot de départ :</label>
        <select value={motChoisi} onChange={e => setMotChoisi(e.target.value)}>
          {mots.map(mot => (
            <option key={mot} value={mot}>{mot}</option>
          ))}
        </select>

        <button onClick={genererTexte} disabled={chargementTexte}>
          {chargementTexte ? "Génération en cours..." : "Générer le texte"}
        </button>

        {texteGenere && (
          <div className="resultat">
            {texteGenere}
          </div>
        )}
      </div>

      {/* ---------- Section 2 : Génération de forme ---------- */}
      <div className="section">
        <h2>Générer une forme</h2>

        <label>Choisir une forme :</label>
        <select value={formeChoisie} onChange={e => setFormeChoisie(e.target.value)}>
          {formes.map(forme => (
            <option key={forme} value={forme}>{forme}</option>
          ))}
        </select>

        <button onClick={genererForme} disabled={chargementForme}>
          {chargementForme ? "Dessin en cours..." : "Générer la forme"}
        </button>

        {/* Affichage direct du SVG dans la page */}
        {svgForme && (
          <div
            className="resultat-forme"
            dangerouslySetInnerHTML={{ __html: svgForme }}
          />
        )}
      </div>

    </div>
  );
}

export default App;