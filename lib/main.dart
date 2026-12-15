import 'package:flutter/material.dart';

import 'data/movies_data.dart';
import 'screens/home_screen.dart';
import 'state/watchlist_controller.dart';

void main() => runApp(const MovieApp());

class MovieApp extends StatefulWidget {
  const MovieApp({super.key});

  @override
  State<MovieApp> createState() => _MovieAppState();
}

class _MovieAppState extends State<MovieApp> {
  final watchlist = WatchlistController(createSampleMovies());

  @override
  void dispose() {
    watchlist.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    const background = Color(0xFF101827);
    const surface = Color(0xFF1B2738);
    const accent = Color(0xFF77D9C2);
    final scheme =
        ColorScheme.fromSeed(
          seedColor: accent,
          brightness: Brightness.dark,
        ).copyWith(
          surface: surface,
          primary: accent,
          onPrimary: const Color(0xFF00382C),
        );
    return MaterialApp(
      title: 'Frame Study',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: scheme,
        scaffoldBackgroundColor: background,
        appBarTheme: const AppBarTheme(
          backgroundColor: background,
          foregroundColor: Color(0xFFF0F4F8),
          centerTitle: false,
        ),
        cardTheme: const CardThemeData(
          color: surface,
          elevation: 0,
          margin: EdgeInsets.zero,
        ),
        textTheme: const TextTheme(
          headlineMedium: TextStyle(
            fontWeight: FontWeight.w700,
            letterSpacing: -1,
          ),
          titleLarge: TextStyle(
            fontWeight: FontWeight.w700,
            letterSpacing: -0.3,
          ),
          bodyLarge: TextStyle(height: 1.5),
        ),
      ),
      home: HomeScreen(watchlist: watchlist),
    );
  }
}
