# ADB cheat sheet for this project

One-time setup on the phone: Settings → About phone → tap *Build number* 7 times → Developer options → enable **USB debugging**.
Install Android platform-tools on your computer, connect the phone by USB and accept the prompt.

```bash
adb devices                                   # phone should be listed as "device"
adb shell getprop ro.product.model            # device model for your report
adb shell getprop ro.build.version.release    # Android version for your report

adb install path/to/markor.apk                # install
adb install -r path/to/new-markor.apk         # upgrade in place (keeps data) — upgrade test
adb shell pm list packages | grep -i markor   # find the package name
adb shell am force-stop <package>             # force-stop — relaunch tests
adb uninstall <package>                       # uninstall — reinstall test

adb logcat -c                                 # clear old logs, then reproduce the bug
adb logcat -d > evidence/logcat/AND-0xx.txt   # save the log after a crash/freeze
adb logcat -d | grep -i -E "FATAL|AndroidRuntime|<package>"   # find a crash quickly

adb exec-out screencap -p > evidence/screenshots/AND-0xx.png   # screenshot from the computer
adb shell screenrecord /sdcard/AND-0xx.mp4    # record (Ctrl+C to stop), then:
adb pull /sdcard/AND-0xx.mp4 evidence/screenshots/

adb shell settings put global airplane_mode_on 1   # may need a manual toggle on newer Android
adb shell dumpsys battery set level 10             # simulate low battery
adb shell dumpsys battery reset                    # undo the battery simulation
```
