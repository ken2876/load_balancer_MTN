// This is a basic Flutter widget test.
//
// To perform an interaction with a widget in your test, use the WidgetTester
// utility in the flutter_test package. For example, you can send tap and scroll
// gestures. You can also use WidgetTester to find child widgets in the widget
// tree, read text, and verify that the values of widget properties are correct.

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:momo_client_flutter/main.dart';
import 'package:momo_client_flutter/services/api_service.dart';

void main() {
  testWidgets('App builds and shows title', (WidgetTester tester) async {
    final apiService = ApiService(baseUrl: 'http://127.0.0.1:8000');

    await tester.pumpWidget(MaterialApp(home: MyApp(apiService: apiService)));

    // App should build; verify the HomeScreen app bar title is present
    expect(find.textContaining('MTN MoMo Client'), findsOneWidget);
  });
}
