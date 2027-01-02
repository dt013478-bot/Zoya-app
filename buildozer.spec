[app]
title = Zoya
package.name = zoya
package.domain = org.dev
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.2
requirements = python3,kivy,openssl,certifi
orientation = portrait
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.permissions = INTERNET,ACCESS_NETWORK_STATE,RECORD_AUDIO
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1
