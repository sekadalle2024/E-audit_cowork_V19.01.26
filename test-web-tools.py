"""
Test rapide des outils web browser
"""

import sys
import os

# Ajouter le répertoire py_backend au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'py_backend'))

print("Test 1: Import du module web_browser...")
try:
    from web_browser import WebBrowserTool, web_browser
    print("✅ Module web_browser importé avec succès")
except ImportError as e:
    print(f"❌ Erreur d'import: {e}")
    print("Installez les dépendances: cd py_backend && install-web-tools.bat")
    sys.exit(1)

print("\nTest 2: Création d'une instance...")
try:
    browser = WebBrowserTool()
    print("✅ Instance WebBrowserTool créée")
except Exception as e:
    print(f"❌ Erreur: {e}")
    sys.exit(1)

print("\nTest 3: Test de la fonction fetch...")
try:
    result = WebBrowserTool.fetch_url("https://httpbin.org/get")
    if result["success"]:
        print(f"✅ Fetch réussi - Status: {result['status']}")
    else:
        print(f"❌ Fetch échoué: {result.get('error', 'Unknown error')}")
except Exception as e:
    print(f"❌ Erreur fetch: {e}")

print("\nTest 4: Vérification de l'intégration dans agent_cowork...")
try:
    from agent_cowork import WEB_BROWSER_AVAILABLE
    if WEB_BROWSER_AVAILABLE:
        print("✅ Outils web disponibles dans l'agent")
    else:
        print("⚠️ Outils web non disponibles dans l'agent")
except ImportError as e:
    print(f"❌ Erreur d'import agent_cowork: {e}")

print("\n" + "="*50)
print("Tests terminés!")
print("="*50)
print("\nPour installer les dépendances complètes:")
print("  cd py_backend")
print("  install-web-tools.bat")
print("\nPour tester avec l'agent:")
print("  1. Démarrez: start-all.bat")
print("  2. Demandez: 'Va sur httpbin.org et fais une requête GET'")
