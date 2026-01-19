@echo off
echo ========================================
echo  Test des modeles Google AI disponibles
echo ========================================
echo.

cd server

echo Test avec la premiere cle API...
node -e "require('dotenv').config({path:'../.env'}); const { GoogleGenerativeAI } = require('@google/generative-ai'); const genAI = new GoogleGenerativeAI(process.env.GOOGLE_API_KEY_1); async function test() { try { console.log('Test gemini-2.0-flash-exp...'); const model1 = genAI.getGenerativeModel({ model: 'gemini-2.0-flash-exp' }); const result1 = await model1.generateContent('Hello'); console.log('✓ gemini-2.0-flash-exp fonctionne'); } catch(e) { console.log('✗ gemini-2.0-flash-exp:', e.message); } try { console.log('Test gemini-1.5-flash...'); const model2 = genAI.getGenerativeModel({ model: 'gemini-1.5-flash' }); const result2 = await model2.generateContent('Hello'); console.log('✓ gemini-1.5-flash fonctionne'); } catch(e) { console.log('✗ gemini-1.5-flash:', e.message); } try { console.log('Test gemini-1.5-pro...'); const model3 = genAI.getGenerativeModel({ model: 'gemini-1.5-pro' }); const result3 = await model3.generateContent('Hello'); console.log('✓ gemini-1.5-pro fonctionne'); } catch(e) { console.log('✗ gemini-1.5-pro:', e.message); } } test();"

echo.
echo ========================================
pause
