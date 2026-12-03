# Renpy HHG (iOS)

Open-source iOS source code for **Renpy HHG**, a Ren'Py-based visual novel launcher and runtime for iOS built with Xcode.

## Features

- **Ren'Py on iOS**: Landscape-oriented iOS Xcode project configured for running Ren'Py games.
- **File Sharing & In-Place Document Access**: Supports iOS Files app and iTunes File Sharing (`UIFileSharingEnabled` and `LSSupportsOpeningDocumentsInPlace`).
- **Archive Extraction & Game Management**: Includes custom Ren'Py scripts (`base/game/start01.rpy`, `base/game/2.rpy`) for extracting and managing game packages placed in `Documents/games`.
- **Native iOS Integration**: Includes Objective-C/C helpers for StoreKit IAP (`IAPHelper.m`), video playback (`VideoPlayer.m`), logging (`Log.m`), and entry point (`main.c`).

## Project Structure

- `1.xcodeproj/` — Xcode project configuration
- `base/game/` — Custom Ren'Py scripts (`start01.rpy`, `2.rpy`), fonts, and UI assets
- `base/main.py` — Ren'Py iOS startup script
- `IAPHelper.m`, `VideoPlayer.m`, `Log.m`, `main.c` — Native iOS wrapper sources
- `Info.plist`, `Launch Screen.storyboard`, `Media.xcassets/` — App metadata, launch screen, and icons

## Requirements & Build Setup

> **Note:** Large precompiled Ren'Py iOS SDK binaries and engine files (`prebuilt/`, `Frameworks/`, `base/renpy/`, `base/lib/`) are excluded from this repository via `.gitignore`.

1. **Prerequisites**:
   - macOS with Xcode installed
   - [Ren'Py SDK](https://www.renpy.org/) (with iOS support / `renios`)
2. **Restore SDK Binaries**:
   - Use the Ren'Py Launcher to create/update an iOS Xcode project, then copy the generated `prebuilt/`, `Frameworks/`, `base/renpy/`, and `base/lib/` directories into this project root.
3. **Configure Signing in Xcode**:
   - Open `1.xcodeproj` in Xcode.
   - Select your own **Team** (`DEVELOPMENT_TEAM`) and **Bundle Identifier** (`PRODUCT_BUNDLE_IDENTIFIER`) under **Signing & Capabilities**.
4. **Build & Run**:
   - Connect an iOS device or select a simulator and build (`Cmd + R`).

## License

This project is licensed under the [MIT License](LICENSE).
