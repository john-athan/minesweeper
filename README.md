<p align="center">
  <img src="fastlane/metadata/android/en-US/images/icon.png" width="96" alt="Minesweeper icon">
</p>

# Minesweeper

**A Minesweeper for Android that looks like a first-party app, asks for nothing, and plays differently by difficulty.**

No ads. No permissions. No analytics. No internet. Just the game.

[<img src="https://fdroid.gitlab.io/artwork/badge/get-it-on.png" alt="Get it on F-Droid" height="80">](https://f-droid.org/packages/io.github.johnathan.minesweeper)

> Live on F-Droid. Its update bot picks up new tags on its own schedule, so the newest GitHub release can lag there for a while.

---

Every other Minesweeper on Android is either a privacy nightmare stuffed with ads and trackers, or a bare-bones port that looks like it was built in 2009. This one is neither.

Built from scratch with Jetpack Compose and Material 3, it looks and feels like a first-party Google app. Material You dynamic colour adapts the entire palette to your wallpaper. Spring physics, ripple flood-fill animations, screen shake on game over.

The three built-in difficulty modes are mechanically distinct, not just bigger grids:

- **Easy**, 9×9, classic rules, guaranteed safe first click
- **Medium**, 12×12, higher mine density, 5-minute countdown, only your clicked cell is safe at the start
- **Hard**, 14×14, safe on the tapped cell only, no chord reveal, 3-minute countdown, **fog of war**, revealed cells fade out after 6 seconds and you must hold the mine map in your head

Fog of war is a novel mechanic that doesn't exist in any other Minesweeper app. It turns a memory game into a memory game.

Past the three presets there is a **Custom** mode: pick a grid anywhere from 5×5 to 20×20, set the mine count, and switch fog of war and safe-start on or off independently. No countdown, chord stays on, custom is about layout, not time pressure.

The grid always fills the screen. Cells scale to any device. No zooming, no tiny tap targets.

Best time and win count are tracked per preset (Easy, Medium, Hard) and shown in the win/lose banner, stored locally with plain Android SharedPreferences.

A flag mode toggle above the board swaps tap and long-press: tap flags an unrevealed cell, long-press reveals it.

---

## Screenshots

<p float="left">
  <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/01.png" width="30%" alt="Medium mode in-game" />
  <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/02.png" width="30%" alt="Hard mode, fog of war" />
  <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/03.png" width="30%" alt="Game over" />
</p>

---

## Building

It runs on Android 16 or newer (minimum SDK 36); an older phone will not install it. Requirements to build: JDK 21, Android SDK 37.1 to compile against (the app itself targets 36), Gradle (wrapper included).

```bash
git clone https://github.com/john-athan/minesweeper
cd minesweeper
./gradlew assembleDebug
# APK → app/build/outputs/apk/debug/app-debug.apk
```

Release build (unsigned):
```bash
./gradlew assembleRelease
```

---

## Tech stack

| Layer | Technology |
|---|---|
| Language | Kotlin 2.5.0 |
| UI | Jetpack Compose (BOM 2026.11.01) |
| Design system | Material 3 |
| Dynamic colour | Material You |
| Build | AGP 9.5.3, Gradle 9.9.2 |
| Min SDK | 36 (Android 16) |

All dependencies are Apache 2.0 licensed (AndroidX / Jetpack). No third-party libraries, no trackers, no network calls of any kind.

---

## License

GPL-3.0-or-later, see [LICENSE](LICENSE).
