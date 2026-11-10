@echo off
echo ===================================================
echo Pushing TuniSovereign-AI to GitHub...
echo Repository: https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git
echo ===================================================

"C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\IDE\CommonExtensions\Microsoft\TeamFoundation\Team Explorer\Git\cmd\git.exe" push -u origin main

echo.
if %ERRORLEVEL% EQU 0 (
    echo ===================================================
    echo SUCCESS: Repository successfully pushed to GitHub!
    echo URL: https://github.com/m00hamednajib04/projet-bayoudhi-ds-2
    echo ===================================================
) else (
    echo ===================================================
    echo Push incomplete. If prompted, please complete GitHub authentication in your browser or enter your Personal Access Token.
    echo ===================================================
)
pause

