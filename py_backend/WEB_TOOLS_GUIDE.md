# Guide des Outils Web Browser

L'agent Cowork dispose maintenant d'outils puissants pour manipuler des navigateurs web et faire des requêtes HTTP.

## Installation

```bash
cd py_backend
install-web-tools.bat
```

## Outils Disponibles

### 1. Playwright (Recommandé)

Navigation web moderne et rapide avec API asynchrone.

**Exemples d'utilisation :**

```python
# Démarrer le navigateur
await web_browser.start_playwright(headless=False)

# Naviguer vers une page
await web_browser.navigate_playwright("https://example.com")

# Cliquer sur un élément
await web_browser.click_playwright("#button-id")

# Remplir un formulaire
await web_browser.fill_playwright("#email", "test@example.com")

# Récupérer du texte
text = await web_browser.get_text_playwright("h1")

# Prendre une capture d'écran
await web_browser.screenshot_playwright("page.png")

# Exécuter du JavaScript
result = await web_browser.execute_js_playwright("document.title")

# Fermer le navigateur
await web_browser.close_playwright()
```

### 2. Selenium

Automatisation navigateur classique, compatible avec tous les navigateurs.

**Exemples d'utilisation :**

```python
# Démarrer le navigateur
web_browser.start_selenium(headless=False)

# Naviguer vers une page
web_browser.navigate_selenium("https://example.com")

# Cliquer sur un élément (CSS selector)
web_browser.click_selenium("#button-id", by="css")

# Cliquer avec XPath
web_browser.click_selenium("//button[@id='submit']", by="xpath")

# Remplir un formulaire
web_browser.fill_selenium("#email", "test@example.com", by="css")

# Fermer le navigateur
web_browser.close_selenium()
```

### 3. Requêtes HTTP (fetch)

Faire des requêtes HTTP simples sans navigateur.

**Exemples d'utilisation :**

```python
# GET request (synchrone)
response = fetch("https://api.example.com/data")
print(response["status"])
print(response["text"])

# POST request
response = fetch(
    "https://api.example.com/submit",
    method="POST",
    headers={"Content-Type": "application/json"},
    data={"key": "value"}
)

# GET request (asynchrone)
response = await fetch_async("https://api.example.com/data")

# Avec requests directement
import requests
response = requests.get("https://api.example.com")
print(response.json())

# Avec httpx (async)
import httpx
async with httpx.AsyncClient() as client:
    response = await client.get("https://api.example.com")
    print(response.json())
```

## Cas d'Usage

### Scraping Web

```python
# Avec Playwright
await web_browser.start_playwright()
await web_browser.navigate_playwright("https://example.com/products")

# Récupérer tous les titres de produits
titles = await web_browser.execute_js_playwright("""
    Array.from(document.querySelectorAll('.product-title'))
        .map(el => el.textContent)
""")

await web_browser.close_playwright()
```

### Automatisation de Formulaires

```python
# Remplir un formulaire de connexion
await web_browser.start_playwright()
await web_browser.navigate_playwright("https://example.com/login")
await web_browser.fill_playwright("#username", "user@example.com")
await web_browser.fill_playwright("#password", "password123")
await web_browser.click_playwright("#login-button")
await web_browser.screenshot_playwright("logged-in.png")
await web_browser.close_playwright()
```

### Tests E2E

```python
# Tester un workflow complet
await web_browser.start_playwright()
await web_browser.navigate_playwright("https://example.com")

# Vérifier le titre
title = await web_browser.execute_js_playwright("document.title")
assert "Example" in title

# Cliquer et vérifier
await web_browser.click_playwright("#menu-button")
text = await web_browser.get_text_playwright("#menu-content")
assert "Menu" in text

await web_browser.close_playwright()
```

### API Testing

```python
# Tester une API REST
response = fetch("https://api.example.com/users/1")
assert response["status"] == 200

data = json.loads(response["text"])
assert "name" in data

# POST avec authentification
response = fetch(
    "https://api.example.com/users",
    method="POST",
    headers={
        "Authorization": "Bearer token123",
        "Content-Type": "application/json"
    },
    data={"name": "John", "email": "john@example.com"}
)
assert response["status"] == 201
```

## Sélecteurs CSS vs XPath

### CSS Selectors (Recommandé)
- Plus simples et lisibles
- Plus rapides
- Exemples :
  - `#id` : élément avec id
  - `.class` : éléments avec classe
  - `div.class` : div avec classe
  - `input[type="text"]` : input de type text
  - `div > p` : p enfant direct de div

### XPath
- Plus puissants pour navigation complexe
- Exemples :
  - `//button[@id='submit']` : button avec id
  - `//div[contains(@class, 'product')]` : div contenant la classe
  - `//a[text()='Click me']` : lien avec texte exact

## Bonnes Pratiques

1. **Toujours fermer les navigateurs** après utilisation
2. **Utiliser headless=True** en production pour économiser les ressources
3. **Gérer les erreurs** avec try/except
4. **Attendre le chargement** des éléments avant interaction
5. **Limiter les captures d'écran** pour économiser l'espace disque

## Dépannage

### Playwright ne démarre pas
```bash
# Réinstaller les navigateurs
playwright install chromium
```

### Selenium ChromeDriver introuvable
```bash
# Installer ChromeDriver
pip install webdriver-manager
```

### Timeout lors du chargement
```python
# Augmenter le timeout
await web_browser.navigate_playwright("https://slow-site.com")
# Playwright attend automatiquement le chargement réseau
```

## Exemples Complets

Voir les exemples dans `examples/web_automation/` pour des cas d'usage complets.
