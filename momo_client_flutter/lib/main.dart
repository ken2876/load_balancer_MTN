import 'package:flutter/material.dart';
import 'screens/home_screen_new.dart';
import 'services/api_service.dart';

void main() {
  final apiService = ApiService(baseUrl: 'http://127.0.0.1:8000');
  runApp(MyApp(apiService: apiService));
}

class MyApp extends StatelessWidget {
  final ApiService apiService;

  const MyApp({required this.apiService, super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'MTN MoMo Client',
      theme: ThemeData(primarySwatch: Colors.green),
      home: HomeScreenNew(apiService: apiService),
    );
  }
}
