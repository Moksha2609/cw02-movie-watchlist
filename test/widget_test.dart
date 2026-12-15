import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:movie_watchlist_app/main.dart';

void main() {
  testWidgets('Movie details show the selected movie and navigate back', (
    tester,
  ) async {
    await tester.pumpWidget(const MovieApp());
    await tester.pumpAndSettle();
    expect(find.text('Movie library'), findsOneWidget);
    await tester.tap(find.text('Inception'));
    await tester.pumpAndSettle();
    expect(find.text('Synopsis'), findsOneWidget);
    expect(find.text('Leonardo DiCaprio'), findsOneWidget);
    expect(find.byType(Image), findsOneWidget);
    await tester.pageBack();
    await tester.pumpAndSettle();
    expect(find.text('Movie library'), findsOneWidget);
  });

  testWidgets('Watchlist reflects saves and removals during the session', (
    tester,
  ) async {
    await tester.pumpWidget(const MovieApp());
    await tester.pumpAndSettle();
    await tester.tap(find.text('View Watchlist'));
    await tester.pumpAndSettle();
    expect(find.text('Your watchlist is empty'), findsOneWidget);
    await tester.pageBack();
    await tester.pumpAndSettle();
    await tester.tap(find.text('Inception'));
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Add to watchlist'));
    await tester.pumpAndSettle();
    expect(find.byTooltip('Remove from watchlist'), findsOneWidget);
    await tester.pageBack();
    await tester.pumpAndSettle();
    await tester.tap(find.text('View Watchlist'));
    await tester.pumpAndSettle();
    expect(find.text('Inception'), findsOneWidget);
    expect(find.text('The Matrix'), findsNothing);
    await tester.tap(find.text('Inception'));
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Remove from watchlist'));
    await tester.pumpAndSettle();
    await tester.pageBack();
    await tester.pumpAndSettle();
    expect(find.text('Your watchlist is empty'), findsOneWidget);
  });
}
