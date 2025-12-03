## Simple Run Guide - All You Need

### 1. First time only (install dependencies)

```bash
# Backend
cd fog_server
pip install -r requirements.txt

# Flutter
cd ../client_flutter
flutter pub get
```

### 2. Every time you start the system (6 terminals)

#### Terminal 1 – Server 1
```bash
cd fog_server
python run_server1.py
```

#### Terminal 2 – Fog 2
```bash
cd fog_server
python run_fog2.py
```

#### Terminal 3 – Fog 3
```bash
cd fog_server
python run_fog3.py
```

#### Terminal 4 – Fog 4
```bash
cd fog_server
python run_fog4.py
```

#### Terminal 5 – Admin dashboard
```bash
cd fog_server
python run_dashboard.py
```

Then open dashboard in a browser:

```text
http://localhost:8080
```

#### Terminal 6 – Flutter app (local Wi‑Fi mode)
```bash
cd client_flutter
flutter run
```

### 3. Optional: expose to internet with localtunnel

In a new terminal (while fog servers are running):

```bash
# Expose dashboard (optional)
lt --port 8080

# Expose Server 1 API (required for friends on other Wi‑Fi / 4G)
lt --port 5000 --subdomain fogdemo
```

Then in `client_flutter/lib/utils/server_api.dart` set:

```dart
static List<String> servers = [
  "https://fogdemo.loca.lt/position", // use the URL printed by lt
];
```
to see the password : https://loca.lt/mytunnelpassword

Rebuild and reinstall the APK:

```bash
cd client_flutter
flutter clean
flutter pub get
flutter build apk --release
```

Now friends on any network can use the app as long as:

- Your fog servers are running.
- The `lt --port 5000` tunnel is running.


