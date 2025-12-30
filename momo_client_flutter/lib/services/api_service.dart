import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/transaction.dart';

class ApiService {
  final String baseUrl;

  ApiService({required this.baseUrl});

  Future<Map<String, dynamic>> routeRequest() async {
    final response = await http.post(Uri.parse('$baseUrl/route'));
    if (response.statusCode == 200) {
      return jsonDecode(response.body) as Map<String, dynamic>;
    } else {
      throw Exception('Failed to route request: ${response.statusCode}');
    }
  }

  Future<Map<String, dynamic>> getMetrics() async {
    final response = await http.get(Uri.parse('$baseUrl/metrics'));
    if (response.statusCode == 200) {
      return jsonDecode(response.body) as Map<String, dynamic>;
    } else {
      throw Exception('Failed to fetch metrics: ${response.statusCode}');
    }
  }

  Future<Map<String, dynamic>> predict(List features) async {
    final response = await http.post(
      Uri.parse('$baseUrl/predict'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({'features': features}),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body) as Map<String, dynamic>;
    } else {
      throw Exception('Failed to predict: ${response.statusCode}');
    }
  }

  Future<Map<String, dynamic>> sendTransaction(Transaction txn) async {
    final response = await http.post(
      Uri.parse('$baseUrl/transaction'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode(txn.toJson()),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body) as Map<String, dynamic>;
    } else {
      throw Exception('Failed to send transaction: ${response.statusCode}');
    }
  }
}
