# TuniSkill-DID (Track 06) — Defense Demo Video Script
**Project:** Autonomous University-to-Industry Skills-Mismatch Auditor & W3C Verifiable Credential Marketplace  
**Track:** Track 06  
**Duration:** 8–10 minutes  

---

## Scene 1: Opening & Problem Statement (1 min)

**Voiceover:**
> "Bonjour, nous présentons TuniSkill-DID, Track 06 du projet DS2 à l'ISG Tunis, encadré par le professeur Chaouki Bayoudhi."

> "Le problème : les entreprises tunisiennes — Vermeg, Sofrecom, Instadeep — peinent à vérifier les compétences réelles des diplômés. Les CV papier ne prouvent pas la maîtrise de Django 6, GraphQL ou gRPC."

> "Notre solution : un système autonome qui audite les dépôts GitHub, mesure l'alignement des compétences avec les standards de l'industrie, et émet des Verifiable Credentials W3C ancrées on-chain."

**Screen:** Show the Streamlit Command Center hero banner with Track 06 badges.

---

## Scene 2: Architecture Overview (1.5 min)

**Screen:** Defense slide 2 (6-Layer Architecture).

**Voiceover:**
> "L'architecture se compose de 6 couches distinctes :
> 1. Django 6 avec triple protocole REST, GraphQL DataLoader, et gRPC proto3.
> 2. Authentification SimpleJWT avec 4 rôles RBAC : Student, Mentor Auditor, Enterprise Recruiter, et Agent Service.
> 3. Un agent autonome d'audit de compétences analysant le code source.
> 4. GraphQL avec DataLoader éliminant 100% des requêtes N+1.
> 5. Credentials W3C avec identifiants décentralisés `did:tunis:*` et ancrage EVM.
> 6. Cockpit interactif Streamlit avec carte OpenStreetMap."

---

## Scene 3: Live Demo — Registration & JWT Auth (1.5 min)

**Screen:** Terminal + Postman / httpie

```bash
# 1. Register a new student
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"demo_student","email":"demo@isg.tn","password":"Demo2026!","confirm_password":"Demo2026!","role":"STUDENT","university_or_company":"ISG Tunis","governorate":"Tunis"}'

# 2. Login and get JWT with custom claims
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"demo_student","password":"Demo2026!"}'
```

**Voiceover:**
> "On crée un utilisateur étudiant. Le token JWT retourné contient les claims personnalisés : role, university, governorate, et did_identifier."

---

## Scene 4: Live Demo — GraphQL with DataLoader (1.5 min)

**Screen:** GraphQL playground at `http://127.0.0.1:8000/graphql/`

```graphql
query {
  academicCohorts(institution: "ISG Tunis") {
    name
    institution
    submissions {
      projectTitle
      githubRepoUrl
      status
      auditFinding {
        skillsMatchScore
        auditVerdict
        detectedSkillsJson
      }
      credential {
        w3cVcJwtHash
        onChainTxHash
        isVerifiedOnChain
      }
    }
  }
}
```

**Voiceover:**
> "Cette requête GraphQL charge les cohorts, leurs soumissions, les résultats d'audit, ET les credentials W3C — tout en une seule requête SQL grâce au DataLoader injecté dans le context."

---

## Scene 5: Live Demo — gRPC Telemetry Stream (1 min)

**Screen:** Two terminal windows side by side.

```bash
# Terminal 1: Start gRPC server
python grpc_service/server.py

# Terminal 2: Run simulator client
python simulator/tunisian_simulator.py
```

**Voiceover:**
> "Le serveur gRPC écoute sur le port 50051. Le simulateur envoie un flux continu de paquets de télémétrie — complexité cyclomatique, couverture de tests — et détecte automatiquement les anomalies."

---

## Scene 6: Live Demo — Streamlit Cockpit (1.5 min)

**Screen:** Streamlit dashboard with all 5 tabs.

**Voiceover:**
> "Le cockpit offre 5 onglets :
> 1. La carte des universités tunisiennes sur OpenStreetMap — sans watermark ni clé API.
> 2. Le radar de compétences comparant l'étudiant aux exigences de l'industrie.
> 3. L'auditeur autonome analysant le repository GitHub en temps réel.
> 4. L'explorateur de credentials W3C avec les hashes cryptographiques et les DIDs.
> 5. Le tableau des endpoints multi-protocoles."

---

## Scene 7: Test Suite & Conclusion (1 min)

**Screen:** Terminal showing pytest results.

```bash
python -m pytest tests/test_e2e_pipeline.py -v
# 7 passed in 7.90s
```

**Voiceover:**
> "7 tests automatisés couvrent toutes les couches : RBAC, registration, permissions, validation, GraphQL DataLoader, gRPC, et intégrité des credentials W3C. Tous passent à 100%."

> "Merci de votre attention. TuniSkill-DID, Track 06, ISG Tunis, DS2 Capstone 2026–2027."
