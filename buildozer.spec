
[app]

title = Math Master 3000

package.name = mathmaster3000
package.domain = org.mathmaster

source.dir = .
source.include_exts = py,kv,png,jpg,atlas

version = 1.1

requirements = python3,kivy,sympy,mpmath

orientation = portrait

fullscreen = 0

[buildozer]

log_level = 2

warn_on_root = 1

[android]

android.api = 35
android.minapi = 23

android.archs = arm64-v8a, armeabi-v7a

android.accept_sdk_license = True
