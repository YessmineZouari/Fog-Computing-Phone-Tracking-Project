# Location Permission Fix

## Problem
```
Error getting location: User denied permissions to access the device's location.
```

## Solution Applied

I've added proper location permission handling to the app:

1. **Permission Request:** App now requests location permission when map screen opens
2. **Permission Check:** Checks if location services are enabled
3. **User Dialog:** Shows helpful dialog if permission is denied
4. **Settings Link:** Provides button to open app settings

## What Changed

### 1. Added Permission Handler Package
- Added `permission_handler: ^11.0.0` to `pubspec.yaml`

### 2. Updated Map Screen
- Added permission request before getting location
- Shows dialog if permission denied
- Handles all permission states properly

## How to Fix

### Step 1: Rebuild the App
```bash
cd client_flutter
flutter clean
flutter pub get
flutter run
```

### Step 2: Grant Permission
When the app opens the map screen:
1. **Permission dialog appears** - Click "Allow" or "While using app"
2. **If you denied before:**
   - A dialog will appear explaining the issue
   - Click "Open Settings" button
   - Go to App Permissions → Location → Allow

### Step 3: For Android Emulator
If using Android emulator:
1. Go to Settings → Apps → client_flutter
2. Permissions → Location → Allow

### Step 4: For Physical Device
1. When permission dialog appears, tap "Allow"
2. Or go to: Settings → Apps → client_flutter → Permissions → Location

## Expected Behavior

### First Time Opening Map:
1. App checks if location services enabled
2. App requests location permission
3. User sees permission dialog
4. User grants permission
5. Location tracking starts
6. Map shows your location (blue icon)

### If Permission Denied:
1. Dialog appears explaining the issue
2. "Open Settings" button opens app settings
3. User can grant permission manually
4. App will work after permission granted

## Testing

After rebuilding:
1. Open app
2. Enter phone number
3. Click "Commencer le suivi"
4. **Permission dialog should appear**
5. Click "Allow"
6. Map should show your location

## Troubleshooting

### Still Getting Permission Errors?

1. **Uninstall and Reinstall:**
   ```bash
   flutter clean
   flutter run
   ```
   (This clears old permission state)

2. **Check Android Settings:**
   - Settings → Apps → client_flutter
   - Permissions → Location → Should be "Allowed"

3. **For Emulator:**
   - Make sure location is enabled in emulator settings
   - Extended Controls (three dots) → Location → Set coordinates

4. **Check Logs:**
   - Look for "Location permission granted" messages
   - No more "User denied permissions" errors

## Success Indicators

✅ Permission dialog appears when opening map  
✅ No "User denied permissions" errors  
✅ Blue location icon appears on map  
✅ Location updates every 10 seconds  
✅ No permission-related crashes  

