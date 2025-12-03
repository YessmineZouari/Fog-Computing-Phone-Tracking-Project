# Google Maps API Key Setup

## Problem
The app crashes with error:
```
API key not found. Check that <meta-data android:name="com.google.android.geo.API_KEY" android:value="your API key"/> is in the <application> element of AndroidManifest.xml
```

## Solution: Get a Google Maps API Key

### Step 1: Create Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Sign in with your Google account
3. Click "Select a project" → "New Project"
4. Enter project name (e.g., "Fog Tracking App")
5. Click "Create"

### Step 2: Enable Maps SDK for Android
1. In Google Cloud Console, go to "APIs & Services" → "Library"
2. Search for "Maps SDK for Android"
3. Click on it and click "Enable"

### Step 3: Create API Key
1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "API Key"
3. Copy the API key that appears

### Step 4: Restrict API Key (Recommended for Production)
1. Click on the API key you just created
2. Under "Application restrictions", select "Android apps"
3. Click "Add an item"
4. Enter your package name: `com.example.client_flutter`
5. Get your SHA-1 certificate fingerprint:
   ```bash
   cd android
   ./gradlew signingReport
   ```
   Look for "SHA1" under "Variant: debug"
6. Paste the SHA-1 fingerprint
7. Under "API restrictions", select "Restrict key"
8. Check "Maps SDK for Android"
9. Click "Save"

### Step 5: Add API Key to App
1. Open `android/app/src/main/AndroidManifest.xml`
2. Find the line: `android:value="YOUR_API_KEY_HERE"`
3. Replace `YOUR_API_KEY_HERE` with your actual API key
4. Save the file

### Step 6: Rebuild App
```bash
flutter clean
flutter run
```

## Quick Test (Without API Key - Limited Functionality)

For testing purposes, you can use a placeholder, but the map won't work:
- The app will still run but show a blank map
- Location tracking will work
- Map display will not work

## Alternative: Use OpenStreetMap (No API Key Needed)

If you don't want to use Google Maps, you can switch to `flutter_map` which uses OpenStreetMap and doesn't require an API key. However, this requires code changes.

## Notes

- **Free Tier:** Google Maps provides $200 free credit per month (enough for most development/testing)
- **Billing:** You need to enable billing, but won't be charged unless you exceed free tier
- **Development:** For development, you can use an unrestricted key (less secure but easier)

## Troubleshooting

### "API key not valid"
- Check that you copied the entire API key
- Verify Maps SDK for Android is enabled
- Check API key restrictions match your package name and SHA-1

### "This API project is not authorized"
- Make sure Maps SDK for Android is enabled in your project
- Check that billing is enabled (required even for free tier)

### Map shows but is blank
- Check API key restrictions
- Verify package name matches
- Check SHA-1 certificate fingerprint

