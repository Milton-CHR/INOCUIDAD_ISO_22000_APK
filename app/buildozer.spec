[app]

title = InocuidadApp

package.name = inocuidadapp
package.domain = org.uagrm

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0


# =========================
# REQUIREMENTS
# =========================

requirements = python3,kivy,requests


# =========================
# ORIENTATION
# =========================

orientation = portrait

fullscreen = 0


# =========================
# ANDROID
# =========================

android.api = 33

android.minapi = 21

android.ndk = 25b

android.archs = arm64-v8a, armeabi-v7a


# =========================
# INTERNET
# =========================

android.permissions = INTERNET


# =========================
# APK DEBUG
# =========================

android.allow_backup = True

android.debug_artifact = apk


# =========================
# ASSETS
# =========================


android.add_assets = assets

[buildozer]

log_level = 2

warn_on_root = 1