"""
Script de test pour vérifier l'installation du backend E-audit
"""

import sys
import importlib

def test_import(module_name, package_name=None):
    """Test l'import d'un module"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name}")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name}: {e}")
        return False

def main():
    print("=" * 60)
    print("Test d'installation Backend E-audit")
    print("=" * 60)
    print()
    
    print(f"Python version: {sys.version}")
    print()
    
    print("Vérification des dépendances:")
    print("-" * 60)
    
    modules = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("pydantic", "Pydantic"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
        ("openpyxl", "OpenPyXL"),
        ("PyPDF2", "PyPDF2"),
        ("docx", "python-docx"),
        ("bs4", "BeautifulSoup4"),
        ("matplotlib", "Matplotlib"),
        ("langchain", "LangChain"),
        ("langchain_core", "LangChain Core"),
        ("langchain_experimental", "LangChain Experimental"),
        ("langchain_google_genai", "LangChain Google GenAI"),
        ("google.generativeai", "Google Generative AI"),
        ("langgraph", "LangGraph"),
    ]
    
    results = []
    for module, name in modules:
        results.append(test_import(module, name))
    
    print()
    print("-" * 60)
    print(f"Résultat: {sum(results)}/{len(results)} modules installés")
    print()
    
    if all(results):
        print("🎉 Toutes les dépendances sont installées correctement!")
        print()
        print("Vous pouvez maintenant démarrer le serveur:")
        print("  python main.py --host 0.0.0.0 --port 5000")
    else:
        print("⚠️ Certaines dépendances sont manquantes.")
        print()
        print("Pour installer les dépendances manquantes:")
        print("  pip install -r requirements.txt")
    
    print()
    print("=" * 60)
    
    # Test des modules locaux
    print()
    print("Vérification des modules locaux:")
    print("-" * 60)
    
    local_modules = [
        "main",
        "langgraph_workflow",
        "bash_executor",
        "pandas_api",
        "pandas_agent",
        "etats_financiers",
        "echantillonnage",
        "mcp_server",
    ]
    
    local_results = []
    for module in local_modules:
        local_results.append(test_import(module))
    
    print()
    print("-" * 60)
    print(f"Résultat: {sum(local_results)}/{len(local_results)} modules locaux OK")
    print()
    
    if all(local_results):
        print("✅ Tous les modules locaux sont accessibles!")
    else:
        print("⚠️ Certains modules locaux sont manquants ou ont des erreurs.")
    
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
