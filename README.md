# Frame Study

A Flutter movie library for CW-02. Browse five films, open their details, and bookmark films in a session watchlist.

## Run locally

Install Flutter and the Android SDK, then run the following commands from the repository root.

```sh
flutter pub get
flutter run
```

Use the bookmark in a movie’s detail screen to add or remove it. Open **View Watchlist** from the library to see saved movies. The watchlist lasts for the current app process and resets when the app restarts.

## Verify and build

```sh
flutter analyze
flutter test
flutter build apk --release
```

The release APK is generated at `build/app/outputs/flutter-apk/app-release.apk`. The Android project uses Flutter’s default debug signing configuration for this coursework build. Configure a production signing key before distributing through an app store.

## Project layout

- `lib/models/movie.dart` defines the movie data passed between screens.
- `lib/data/movies_data.dart` creates the local catalog.
- `lib/screens/` contains the library, details, and watchlist screens.
- `lib/state/watchlist_controller.dart` shares session watchlist changes.
- `assets/images/` contains original, stylized poster illustrations.
- `test/widget_test.dart` covers navigation and watchlist behavior.
- `submission/` contains the critical-thinking document and release APK.

The poster illustrations were generated for this project. Their source is `tools/generate_posters.py`, which requires Pillow. The Word document can be regenerated with `tools/generate_critical_thinking.py` and python-docx.

## Repository

[GitHub repository](https://github.com/Moksha2609/cw02-movie-watchlist)

Development is recorded in separate commits for setup, the catalog, assets, navigation, and the watchlist. The commits were made during one working session.
