[app]
title = PhoneTrackerX
package.name = phonetrackerx
package.domain = org.example
source.dir = .
source.include_exts = py,kv,png,jpg,atlas
version = 1.0.0
requirements = python3,kivy,phonenumbers
orientation = portrait
fullscreen = 0

# This app performs its lookup locally and does not need internet permission.
android.api = 35
android.minapi = 23
android.build_tools_version = 35.0.0
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
