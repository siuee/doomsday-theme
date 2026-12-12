#!/bin/bash
set -e
SDK="$LOCALAPPDATA/Android/Sdk"
BT="$SDK/build-tools/34.0.0"
AJ="$SDK/platforms/android-34/android.jar"
cd "$(dirname "$0")"; mkdir -p dist
rm -rf build && mkdir -p build/classes build/gen
"$BT/aapt2.exe" compile --dir res -o build/res.zip
"$BT/aapt2.exe" link -o build/base.apk -I "$AJ" --manifest AndroidManifest.xml -R build/res.zip --auto-add-overlay \
  --min-sdk-version 27 --target-sdk-version 34 -A assets --version-code 3 --version-name 3.0
javac --release 8 -g -cp "$AJ" -d build/classes src/doom/live/*.java
python -c "import glob
for f in glob.glob('build/classes/doom/live/*.class'):
    b=open(f,'rb').read(); open(f,'wb').write(b.replace(b'MethodParameters',b'MethodParameterz'))"
"$BT/d8.bat" --lib "$AJ" --min-api 27 --output build build/classes/doom/live/*.class
python - <<'EOF'
import zipfile
src=zipfile.ZipFile('build/base.apk'); out=zipfile.ZipFile('build/unsigned.apk','w',zipfile.ZIP_DEFLATED)
for i in src.infolist():
    d=src.read(i.filename)
    if i.filename=='resources.arsc' or i.filename.endswith('.jpg'):
        out.writestr(i,d,zipfile.ZIP_STORED)
    else: out.writestr(i,d)
out.write('build/classes.dex','classes.dex'); out.close()
EOF
"$BT/zipalign.exe" -f -p 4 build/unsigned.apk build/aligned.apk
[ -f doom.keystore ] || keytool -genkeypair -keystore doom.keystore -storepass doompass -keypass doompass -alias doom -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=DoomLive"
"$BT/apksigner.bat" sign --ks doom.keystore --ks-pass pass:doompass --key-pass pass:doompass --out dist/DoomsdayTheme.apk build/aligned.apk
ls -la dist/DoomsdayTheme.apk
