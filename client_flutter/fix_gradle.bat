@echo off
echo Fixing Gradle build issues...
echo.

echo Step 1: Stopping Gradle daemons...
cd android
call gradlew --stop
cd ..

echo.
echo Step 2: Cleaning Flutter build...
call flutter clean

echo.
echo Step 3: Getting Flutter dependencies...
call flutter pub get

echo.
echo Step 4: Clearing Gradle cache...
if exist "%USERPROFILE%\.gradle\caches\8.4" (
    rmdir /s /q "%USERPROFILE%\.gradle\caches\8.4"
    echo Gradle cache cleared
)

echo.
echo Step 5: Clearing Android gradle cache...
if exist "android\.gradle" (
    rmdir /s /q "android\.gradle"
    echo Android gradle cache cleared
)

echo.
echo ========================================
echo Fix complete! Now try: flutter run
echo ========================================
pause

