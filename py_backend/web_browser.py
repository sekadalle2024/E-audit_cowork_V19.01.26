"""
Web Browser Tool - Playwright & Selenium
Permet à l'agent de manipuler un navigateur web
"""

import asyncio
import json
from typing import Optional, Dict, Any, List
from playwright.async_api import async_playwright, Browser, Page
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import requests
import httpx


class WebBrowserTool:
    """Outil de navigation web avec Playwright et Selenium"""
    
    def __init__(self):
        self.playwright_browser: Optional[Browser] = None
        self.playwright_page: Optional[Page] = None
        self.selenium_driver = None
        self.playwright_instance = None
        
    async def start_playwright(self, headless: bool = False) -> str:
        """Démarre un navigateur Playwright"""
        try:
            self.playwright_instance = await async_playwright().start()
            self.playwright_browser = await self.playwright_instance.chromium.launch(headless=headless)
            self.playwright_page = await self.playwright_browser.new_page()
            return "✅ Navigateur Playwright démarré"
        except Exception as e:
            return f"❌ Erreur Playwright: {str(e)}"
    
    async def navigate_playwright(self, url: str) -> str:
        """Navigue vers une URL avec Playwright"""
        try:
            if not self.playwright_page:
                await self.start_playwright()
            
            await self.playwright_page.goto(url, wait_until="networkidle")
            title = await self.playwright_page.title()
            return f"✅ Page chargée: {title}\nURL: {url}"
        except Exception as e:
            return f"❌ Erreur navigation: {str(e)}"
    
    async def click_playwright(self, selector: str) -> str:
        """Clique sur un élément avec Playwright"""
        try:
            if not self.playwright_page:
                return "❌ Navigateur non démarré"
            
            await self.playwright_page.click(selector)
            return f"✅ Cliqué sur: {selector}"
        except Exception as e:
            return f"❌ Erreur clic: {str(e)}"
    
    async def fill_playwright(self, selector: str, text: str) -> str:
        """Remplit un champ avec Playwright"""
        try:
            if not self.playwright_page:
                return "❌ Navigateur non démarré"
            
            await self.playwright_page.fill(selector, text)
            return f"✅ Champ rempli: {selector}"
        except Exception as e:
            return f"❌ Erreur remplissage: {str(e)}"
    
    async def get_text_playwright(self, selector: str) -> str:
        """Récupère le texte d'un élément avec Playwright"""
        try:
            if not self.playwright_page:
                return "❌ Navigateur non démarré"
            
            text = await self.playwright_page.text_content(selector)
            return text or ""
        except Exception as e:
            return f"❌ Erreur récupération texte: {str(e)}"
    
    async def screenshot_playwright(self, path: str = "screenshot.png") -> str:
        """Prend une capture d'écran avec Playwright"""
        try:
            if not self.playwright_page:
                return "❌ Navigateur non démarré"
            
            await self.playwright_page.screenshot(path=path)
            return f"✅ Capture d'écran: {path}"
        except Exception as e:
            return f"❌ Erreur capture: {str(e)}"
    
    async def execute_js_playwright(self, script: str) -> Any:
        """Exécute du JavaScript avec Playwright"""
        try:
            if not self.playwright_page:
                return "❌ Navigateur non démarré"
            
            result = await self.playwright_page.evaluate(script)
            return result
        except Exception as e:
            return f"❌ Erreur JS: {str(e)}"
    
    async def close_playwright(self) -> str:
        """Ferme le navigateur Playwright"""
        try:
            if self.playwright_page:
                await self.playwright_page.close()
            if self.playwright_browser:
                await self.playwright_browser.close()
            if self.playwright_instance:
                await self.playwright_instance.stop()
            
            self.playwright_page = None
            self.playwright_browser = None
            self.playwright_instance = None
            return "✅ Navigateur Playwright fermé"
        except Exception as e:
            return f"❌ Erreur fermeture: {str(e)}"
    
    def start_selenium(self, headless: bool = False) -> str:
        """Démarre un navigateur Selenium"""
        try:
            options = Options()
            if headless:
                options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            self.selenium_driver = webdriver.Chrome(options=options)
            return "✅ Navigateur Selenium démarré"
        except Exception as e:
            return f"❌ Erreur Selenium: {str(e)}"
    
    def navigate_selenium(self, url: str) -> str:
        """Navigue vers une URL avec Selenium"""
        try:
            if not self.selenium_driver:
                self.start_selenium()
            
            self.selenium_driver.get(url)
            title = self.selenium_driver.title
            return f"✅ Page chargée: {title}\nURL: {url}"
        except Exception as e:
            return f"❌ Erreur navigation: {str(e)}"
    
    def click_selenium(self, selector: str, by: str = "css") -> str:
        """Clique sur un élément avec Selenium"""
        try:
            if not self.selenium_driver:
                return "❌ Navigateur non démarré"
            
            by_type = By.CSS_SELECTOR if by == "css" else By.XPATH
            element = WebDriverWait(self.selenium_driver, 10).until(
                EC.element_to_be_clickable((by_type, selector))
            )
            element.click()
            return f"✅ Cliqué sur: {selector}"
        except Exception as e:
            return f"❌ Erreur clic: {str(e)}"
    
    def fill_selenium(self, selector: str, text: str, by: str = "css") -> str:
        """Remplit un champ avec Selenium"""
        try:
            if not self.selenium_driver:
                return "❌ Navigateur non démarré"
            
            by_type = By.CSS_SELECTOR if by == "css" else By.XPATH
            element = WebDriverWait(self.selenium_driver, 10).until(
                EC.presence_of_element_located((by_type, selector))
            )
            element.clear()
            element.send_keys(text)
            return f"✅ Champ rempli: {selector}"
        except Exception as e:
            return f"❌ Erreur remplissage: {str(e)}"
    
    def close_selenium(self) -> str:
        """Ferme le navigateur Selenium"""
        try:
            if self.selenium_driver:
                self.selenium_driver.quit()
                self.selenium_driver = None
            return "✅ Navigateur Selenium fermé"
        except Exception as e:
            return f"❌ Erreur fermeture: {str(e)}"
    
    @staticmethod
    def fetch_url(url: str, method: str = "GET", headers: Optional[Dict] = None, 
                  data: Optional[Dict] = None) -> Dict[str, Any]:
        """Fait une requête HTTP avec requests"""
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers or {},
                json=data
            )
            return {
                "status": response.status_code,
                "headers": dict(response.headers),
                "text": response.text[:5000],  # Limite à 5000 caractères
                "success": response.ok
            }
        except Exception as e:
            return {
                "status": 0,
                "error": str(e),
                "success": False
            }
    
    @staticmethod
    async def fetch_url_async(url: str, method: str = "GET", headers: Optional[Dict] = None,
                              data: Optional[Dict] = None) -> Dict[str, Any]:
        """Fait une requête HTTP asynchrone avec httpx"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.request(
                    method=method,
                    url=url,
                    headers=headers or {},
                    json=data
                )
                return {
                    "status": response.status_code,
                    "headers": dict(response.headers),
                    "text": response.text[:5000],
                    "success": response.is_success
                }
        except Exception as e:
            return {
                "status": 0,
                "error": str(e),
                "success": False
            }


# Instance globale
web_browser = WebBrowserTool()
