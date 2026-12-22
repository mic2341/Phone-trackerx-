[app]

title = PhoneTrackX
package.name = phonetrackx
package.domain = org.mic2341

source.dir = .
source.include_exts = py,kv,png,jpg,atlas

version = 1.0

requirements = python3,kivy,requests,python-dotenv,phonenumbers

orientation = portrait

fullscreen = 0

android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True

# Let Buildozer/SDK resolve build-tools cleanly, or set to a version confirmed by your Verify step:
# android.build_tools_version = 34.0.0

# Optional: pin an NDK version once you confirm which one your p4a/Buildozer release expects
# android.ndk = 25b

[buildozer]

log_level = 2
warn_on_root = 1
