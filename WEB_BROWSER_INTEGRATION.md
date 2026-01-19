# Intégration Web Browser - Agent Cowork

## ✅ Modifications Effectuées

### 1. Scripts de Démarrage/Arrêt Améliorés

**stop-all.bat** - Arrête maintenant TOUS les processus :
- Backend Python (Flask)
- Serveur Node.js (Express)
- Application Electron

**start-all.bat** - Démarre tous les services dans l'ordre :
1. Backend Python sur http://localhost:5000
2. Serveur Node.js sur http://localhost:3001
3. Application Electron

### 2. Outils Web Browser Ajoutés

**Nouvelles dépendances** (`py_backend/requirements.txt`) :
- `playwright>=1.40.0` - Navigation web moderne
- `selenium>=4.15.0` - Automatisation navigateur
- `requests>=2.31.0` - Requêtes HTTP
- `httpx>=0.25.0` - Requêtes HTTP async

**Nouveau module** (`py_backend/web_browser.py`) :
- Classe `WebBrowserTool` avec support Playwright et Selenium
- Méthodes pour navigation, clic, remplissage, screenshots
- Support JavaScript execution
- Requêtes HTTP synchrones et asynchrones

**Intégration dans l'agent** (`py_backend/agent_cowork.py`) :
- Import automatique des outils web
- Ajout dans le contexte Python REPL
- Variables globales disponibles :
  - `web_browser` - Instance de WebBrowserTool
  - `fetch` - Fonction de requête HTTP
  - `fetch_async` - Fonction de requête HTTP async
  - `requests` - Module requests
  - `httpx` - Module httpx

### 3. Documentation

**WEB_TOOLS_GUIDE.md** - Guide complet avec :
- Instructions d'installation
- Exemples d'utilisation Playwright
- Exemples d'utilisation Selenium
- Exemples de requêtes HTTP
- Cas d'usage (scraping, formulaires, tests)
- Bonnes pratiques

**install-web-tools.bat** - Script d'installation automatique

## 🚀 Installation

```bash
# 1. Installer les dépendances
cd py_backend
install-web-tools.bat

# 2. Redémarrer tous les services
cd ..
stop-all.bat
start-all.bat
```

## 📝 Utilisation

L'agent Cowork peut maintenant :

### 1. Naviguer sur le Web

```
Utilisateur: "Va sur google.com et cherche 'Python tutorials'"

Agent: Exécute du code Python avec Playwright pour naviguer et interagir
```

### 2. Scraper des Données

```
Utilisateur: "Récupère tous les titres de produits sur example.com/products"

Agent: Utilise Playwright pour extraire les données
```

### 3. Automatiser des Formulaires

```
Utilisateur: "Remplis le formulaire de contact avec mes infos"

Agent: Remplit automatiquement les champs et soumet
```

### 4. Tester des APIs

```
Utilisateur: "Teste l'API REST sur api.example.com/users"

Agent: Fait des requêtes GET/POST et vérifie les réponses
```

### 5. Prendre des Screenshots

```
Utilisateur: "Prends une capture d'écran de la page d'accueil"

Agent: Navigue et sauvegarde une image
```

## 🔧 Exemples de Code

### Playwright (Async)

```python
# L'agent peut exécuter ce code directement
await web_browser.start_playwright(headless=False)
await web_browser.navigate_playwright("https://example.com")
await web_browser.click_playwright("#button")
text = await web_browser.get_text_playwright("h1")
await web_browser.screenshot_playwright("page.png")
await web_browser.close_playwright()
```

### Selenium (Sync)

```python
web_browser.start_selenium(headless=False)
web_browser.navigate_selenium("https://example.com")
web_browser.click_selenium("#button", by="css")
web_browser.fill_selenium("#email", "test@example.com")
web_browser.close_selenium()
```

### HTTP Requests

```python
# Simple GET
response = fetch("https://api.example.com/data")
print(response["status"], response["text"])

# POST avec données
response = fetch(
    "https://api.example.com/submit",
    method="POST",
    data={"key": "value"}
)
```

## 🎯 Capacités de l'Agent

L'agent peut maintenant :

✅ Naviguer sur n'importe quel site web
✅ Cliquer sur des éléments (boutons, liens)
✅ Remplir des formulaires
✅ Extraire du texte et des données
✅ Exécuter du JavaScript personnalisé
✅ Prendre des captures d'écran
✅ Faire des requêtes HTTP/API
✅ Automatiser des workflows web complets
✅ Tester des applications web
✅ Scraper des données (respecter les CGU)

## ⚠️ Sécurité et Bonnes Pratiques

1. **Toujours fermer les navigateurs** après utilisation
2. **Respecter les robots.txt** et CGU des sites
3. **Limiter la fréquence** des requêtes (rate limiting)
4. **Ne pas stocker** de données sensibles
5. **Utiliser headless=True** en production

## 🐛 Dépannage

### Playwright ne démarre pas
```bash
playwright install chromium
```

### ChromeDriver introuvable (Selenium)
```bash
pip install webdriver-manager
```

### Erreur d'import
```bash
# Réinstaller les dépendances
pip install -r requirements.txt
```

## 📚 Documentation Complète

Voir `py_backend/WEB_TOOLS_GUIDE.md` pour :
- Exemples détaillés
- Cas d'usage avancés
- Sélecteurs CSS vs XPath
- Tests E2E
- API testing

## 🎉 Résultat

L'agent Cowork est maintenant un **agent complet** capable de :
- Exécuter du code Python
- Manipuler des fichiers et données
- Exécuter des commandes système
- **Naviguer et automatiser le web** ✨
- Faire des requêtes HTTP/API
- Tester des applications

C'est un véritable assistant d'automatisation sans restriction !
