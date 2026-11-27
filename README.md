# PVZ Android Bot — cloud APK build scaffold

A small Android project with a GitHub Actions workflow that builds a debug APK in the cloud. This is **not a finished game-playing bot**.

## Build the APK in GitHub Actions (phone-friendly path)
1. Download and extract this ZIP.
2. On GitHub, create a new repository.
3. Upload the extracted project contents to the repository root (including the hidden `.github/workflows/android-apk.yml` workflow folder). The repository should contain `settings.gradle`, `build.gradle`, `app/`, and `.github/` at its root—not a nested `pvz_android_bot/` folder.
4. Open the repository's **Actions** tab and choose **Build Android APK**.
5. Tap **Run workflow** on the `main` branch.
6. When the run completes, open it and download the artifact **PVZ-Bot-debug-apk**.
7. Extract the artifact ZIP; `app-debug.apk` is the installer. Android may ask permission to install apps from that source.

If the Actions tab is not visible, the repository's Actions may need to be enabled in its Settings.

## What this scaffold currently does
- Android launcher screen with buttons to open Accessibility Settings, start, and stop.
- Accessibility service that captures screenshots in a loop and passes them to the Python module.
- Python prototype attempts to identify bright yellow pixels and taps one candidate occasionally.

## Important limitations
- Not a complete PVZ-playing AI. It does not reliably recognize the board, plants, zombie types, seed packets, or sun count, and it does not plant.
- Screen capture and taps require the user to enable the Accessibility service manually.
- The cloud workflow builds a debug APK. It is not Play Store signed.
- Cloud compilation was not run in this environment; the GitHub Actions workflow is included for the user to run and verify.
