# 🎬 TuniSovereign-AI: 5–10 Minute Demo Video Walkthrough Script

> **Target Audience:** Defense Jury & Academic Coordinator (Chaouki Bayoudhi) — ISG Tunis  
> **Course:** AI Engineering and Software Architecture in the Era of AI and AI Agents  
> **Project:** Track 01 — *TunicChain-Sovereign*  
> **Target Video Duration:** 6 to 8 minutes  
> **Video Format:** `.mp4` (Full HD 1080p)  

---

## ⏱️ Video Timeline & Screen Breakdown

| Timecode | Visual Screen / Active Window | Spoken Audio / Narration (English or French) |
| :---: | :--- | :--- |
| **00:00 – 01:15** | PowerPoint Slide 1 & Slide 2 (Architecture Overview) | **Introduction & Problem Scope:** Welcome the jury, present the project scope (Water & Aquifer management in interior governorates: Kasserine, Sidi Bouzid, Gafsa), and explain why a multi-protocol sovereign architecture was chosen. |
| **01:15 – 02:45** | Terminal (`cmd` / PowerShell) running `pytest` & `ml_anomaly.py` | **Engine & Automated Proofs:** Run `python -m pytest tests/test_e2e_pipeline.py -v` (show all 7 tests passing in 9s) and `python backend/tunisovereign_core/ml_anomaly.py` (highlight F1-score = 1.000). |
| **02:45 – 04:30** | Browser at `http://localhost:8501` (Tab 1: Geospatial Cockpit) | **Live Map & Sensor Telemetry:** Show the interactive Plotly map of Tunisia with governorate pins. Explain the 24-hour diurnal sensor wave and the hour-14 anomaly in Kasserine. |
| **04:30 – 06:15** | Browser at `http://localhost:8501` (Tab 2: Darja NLP & LangGraph) | **Stateful Agent Swarm & Self-Correction:** Select **Preset 2 (Quota Breach)**. Click *Trigger Stateful LangGraph Loop*. Point out the agent detecting the breach and self-correcting the allocation down to 4,200L. |
| **06:15 – 07:15** | Browser at `http://localhost:8501` (Tab 4 & Tab 5) + `http://localhost:8000/graphql/` | **ZK Privacy, Solidity & GraphQL:** Show the anchored ZK commitment and explain how salted SHA-256 witnesses protect farmer identities. Briefly show the Strawberry GraphQL Playground. |
| **07:15 – 07:45** | PowerPoint Slide 12 (Conclusion) | **Conclusion:** Summarize the technical achievements, adherence to the 20-point rubric, and thank the jury. |

---

## 🎙️ Word-for-Word Narration Script

### Scene 1: Introduction (00:00 – 01:15)
> *"Bonjour à tous et bienvenue à la présentation du projet de fin d'études DS2 2026–2027 à l'ISG Tunis, préparé sous la coordination de Monsieur Chaouki Bayoudhi.*  
>  
> *Notre projet s'intitule **TuniSovereign-AI**, appliqué au **Track 01 : TunicChain-Sovereign**. Il s'agit d'une architecture souveraine à 6 couches conçue pour répondre à la crise hydrique et à la gestion autonome des aquifères dans les gouvernorats de l'intérieur tunisien, notamment Kasserine, Sidi Bouzid et Gafsa.*  
>  
> *L'architecture intègre Django 6, une passerelle multi-protocoles combinant REST, Strawberry GraphQL avec DataLoader et gRPC binaire, un moteur d'anomalie IsolationForest, un swarm d'agents LangGraph avec boucle d'auto-correction, et une couche blockchain avec preuves Zero-Knowledge sur smart contract Solidity."*

---

### Scene 2: Verification & Machine Learning (01:15 – 02:45)
*(Switch to terminal)*  
> *"Commençons par la vérification rigoureuse de notre architecture.*  
> *Nous exécutons notre suite de tests de bout en bout avec pytest :*  
> `python -m pytest tests/test_e2e_pipeline.py -v`  
> *(Pause 3 seconds while tests pass)*  
> *Comme vous pouvez le voir, les 7 tests unitaires et d'intégration passent à 100% en moins de 10 secondes : authentification RBAC, requêtes GraphQL, détection ML, parsing Darja, protocole FastMCP, auto-correction LangGraph et preuves ZK.*  
>  
> *Regardons maintenant les performances de notre moteur d'anomalie :*  
> `python backend/tunisovereign_core/ml_anomaly.py`  
> *Sur un benchmark de 500 cycles diurnes semi-arides avec 40 anomalies injectées (ruptures de canalisations et stress thermique du Sirocco), notre modèle IsolationForest atteint un F1-score parfait de 1.000, dépassant largement le seuil d'excellence académique."*

---

### Scene 3: Streamlit Geospatial Command Center (02:45 – 04:30)
*(Switch to browser at http://localhost:8501)*  
> *"Passons maintenant au centre de commandement interactif déployé sous Streamlit.*  
> *Ici, nous visualisons la carte interactive de la Tunisie avec nos 8 gouvernorats surveillés. Chaque gouvernorat affiche son code de nœud, son taux d'humidité, sa température et son statut en temps réel.*  
>  
> *En dessous, le graphique de télémétrie sur 24 heures montre la courbe diurne normale et le décrochage critique simulé à la 14ème heure à Kasserine, où l'humidité chute sous le seuil critique de 35%."*

---

### Scene 4: LangGraph Swarm & Self-Correction Gate (04:30 – 06:15)
*(Click on Tab 2: 'Darja NLP & LangGraph Agent')*  
> *"Voici le cœur intelligent du système : l'ingestion en dialecte tunisien (Darja) et l'orchestration LangGraph.*  
> *Sélectionnons le scénario Preset 2, où un agriculteur de Kasserine demande en Darja : 'Urgent Kasserine: a3tini 6500 litra maa chahat el sonda...'.*  
>  
> *6500 Litres dépasse le quota journalier légal du gouvernorat fixé à 4200 Litres par notre serveur FastMCP.*  
> *Cliquons sur 'Trigger Stateful LangGraph Loop'.*  
> *(Click button and pause 2 seconds)*  
>  
> *Regardez la trace d'exécution LangGraph :*  
> 1. *DarjaDialectParserSkill extrait l'intention et le lieu.*  
> 2. *TelemetryAnomalySkill confirme l'anomalie critique.*  
> 3. *FastMCP calcule l'allocation.*  
> 4. *La porte d'auto-correction s'active immédiatement : elle détecte le dépassement et plafonne automatiquement l'allocation à la limite légale de 4200 Litres.*  
> 5. *Le prover ZK ancre la preuve de conformité sur la blockchain."*

---

### Scene 5: Zero-Knowledge Privacy & Smart Contract (06:15 – 07:15)
*(Click on Tab 4: 'Zero-Knowledge Ledger Explorer')*  
> *"Dans cet onglet, nous consultons le registre on-chain. Pourquoi le Zero-Knowledge ?*  
> *Car inscrire en clair les coordonnées GPS d'un agriculteur sur une blockchain publique violerait la confidentialité et le secret commercial de ses récoltes.*  
>  
> *Notre système génère un engagement salé SHA-256 qui prouve mathématiquement que `approved_units <= max_quota` sans jamais divulguer les données privées.*  
> *Le smart contract Solidity `TuniSovereignLedger.sol` vérifie cette contrainte on-chain de manière infalsifiable."*

---

### Scene 6: Conclusion (07:15 – 07:45)
*(Switch back to Slide 12)*  
> *"En conclusion, TuniSovereign-AI démontre comment les technologies d'ingénierie de l'IA les plus avancées — LangGraph, FastMCP, Django 6 multi-protocoles et Zero-Knowledge Blockchain — peuvent être mises au service des défis prioritaires de la Tunisie.*  
>  
> *L'ensemble du code source, de la suite de tests et de la documentation est prêt et reproductible via Docker Compose.*  
> *Merci pour votre attention, et nous sommes à votre disposition pour vos questions."*

