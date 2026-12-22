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
android.build_tools_version = 35.0.0
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
