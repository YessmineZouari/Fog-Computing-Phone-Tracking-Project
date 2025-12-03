# ADB Installation Error Fix

## Problem
```
adb: failed to install
Error: ADB exited with exit code 1
cmd: Failure calling service package: Broken pipe (32)
```

## Quick Fixes (Try in Order)

### Fix 1: Uninstall Old App First
```bash
cd client_flutter
adb uninstall com.example.client_flutter
flutter run
```

### Fix 2: Restart ADB
```bash
adb kill-server
adb start-server
flutter run
```

### Fix 3: Restart Emulator
1. Close the emulator completely
2. Restart Android Studio
3. Start emulator again
4. Wait for it to fully boot
5. Run: `flutter run`

### Fix 4: Cold Boot Emulator
1. Android Studio → AVD Manager
2. Click dropdown arrow (▼) next to your emulator
3. Select "Cold Boot Now"
4. Wait for emulator to start
5. Run: `flutter run`

### Fix 5: Clear App Data
```bash
adb shell pm clear com.example.client_flutter
flutter run
```

### Fix 6: Check Storage Space
```bash
adb shell df /data
```
If storage is full, free up space or create new emulator with more storage.

### Fix 7: Rebuild Clean
```bash
cd client_flutter
flutter clean
flutter pub get
flutter run
```

### Fix 8: Uninstall and Reinstall
```bash
# Uninstall from device
adb uninstall com.example.client_flutter

# Clean build
flutter clean

# Rebuild and install
flutter run
```

## Alternative: Use Physical Device

If emulator keeps having issues:
1. Enable USB debugging on your phone
2. Connect via USB
3. Run: `flutter devices` to see connected device
4. Run: `flutter run -d <device-id>`

## Common Causes

1. **App Already Running:**
   - Solution: Close app completely or uninstall first

2. **ADB Connection Broken:**
   - Solution: Restart ADB server

3. **Emulator State Issues:**
   - Solution: Cold boot emulator

4. **Storage Full:**
   - Solution: Free up space or increase emulator storage

5. **Corrupted Build:**
   - Solution: Clean and rebuild

## Prevention

- Always stop the app before rebuilding
- Use `flutter clean` if you get repeated errors
- Keep emulator storage free (at least 1GB free)

