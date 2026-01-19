@echo off
echo ========================================
echo  Test de configuration Google AI
echo ========================================
echo.

cd server

echo Verification des cles API Google...
node -e "require('dotenv').config({path:'../.env'}); let count=0; let i=1; while(process.env['GOOGLE_API_KEY_'+i]){count++; console.log('Cle '+i+': '+process.env['GOOGLE_API_KEY_'+i].substring(0,10)+'...'); i++;} if(count===0 && process.env.GOOGLE_API_KEY){console.log('Cle unique: '+process.env.GOOGLE_API_KEY.substring(0,10)+'...'); count=1;} console.log('\nTotal: '+count+' cle(s) configuree(s)');"

echo.
echo ========================================
pause
