import 'package:flutter/material.dart';
import '../services/api_service.dart';
import '../models/transaction.dart';

class HomeScreenNew extends StatefulWidget {
  final ApiService apiService;

  const HomeScreenNew({required this.apiService, super.key});

  @override
  State<HomeScreenNew> createState() => _HomeScreenNewState();
}

class _HomeScreenNewState extends State<HomeScreenNew> {
  final _formKey = GlobalKey<FormState>();
  String userId = 'client_001';
  String type = 'cash_out';
  String receiver = 'client_002';
  double amount = 0;
  String result = '';
  String featuresInput = '';

  void _setResult(String text) {
    setState(() => result = text);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('MTN MoMo Client — Load Balancer')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            const Text('Transaction (optional)',
                style: TextStyle(fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            Form(
              key: _formKey,
              child: Column(
                children: [
                  TextFormField(
                    decoration: const InputDecoration(labelText: 'Amount'),
                    keyboardType: TextInputType.number,
                    onChanged: (val) => amount = double.tryParse(val) ?? 0,
                    validator: (val) {
                      if (val == null || val.isEmpty) return null;
                      if (double.tryParse(val) == null) return 'Invalid amount';
                      return null;
                    },
                  ),
                  TextFormField(
                    decoration: const InputDecoration(labelText: 'Receiver ID'),
                    onChanged: (val) => receiver = val,
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),
            ElevatedButton(
              onPressed: () async {
                if (_formKey.currentState!.validate()) {
                  final txn = Transaction(
                    userId: userId,
                    type: type,
                    amount: amount,
                    receiver: receiver,
                  );
                  _setResult('Sending...');
                  try {
                    final response =
                        await widget.apiService.sendTransaction(txn);
                    _setResult(response.toString());
                  } catch (e) {
                    _setResult('Error: $e');
                  }
                }
              },
              child: const Text('Send Transaction (to /transaction)'),
            ),
            const Divider(height: 32),
            const Text('Load Balancer Controls',
                style: TextStyle(fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            ElevatedButton(
              onPressed: () async {
                _setResult('Routing...');
                try {
                  final resp = await widget.apiService.routeRequest();
                  _setResult(resp.toString());
                } catch (e) {
                  _setResult('Error: $e');
                }
              },
              child: const Text('Route Request (/route)'),
            ),
            const SizedBox(height: 8),
            ElevatedButton(
              onPressed: () async {
                _setResult('Fetching metrics...');
                try {
                  final resp = await widget.apiService.getMetrics();
                  _setResult(resp.toString());
                } catch (e) {
                  _setResult('Error: $e');
                }
              },
              child: const Text('Get Metrics (/metrics)'),
            ),
            const SizedBox(height: 12),
            TextFormField(
              decoration:
                  const InputDecoration(labelText: 'Features (comma separated)'),
              onChanged: (v) => featuresInput = v,
            ),
            const SizedBox(height: 8),
            ElevatedButton(
              onPressed: () async {
                _setResult('Predicting...');
                try {
                  final features = featuresInput
                      .split(',')
                      .map((s) => s.trim())
                      .where((s) => s.isNotEmpty)
                      .toList();
                  final resp = await widget.apiService.predict(features);
                  _setResult(resp.toString());
                } catch (e) {
                  _setResult('Error: $e');
                }
              },
              child: const Text('Predict (/predict)'),
            ),
            const SizedBox(height: 20),
            const Text('Result:', style: TextStyle(fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            SelectableText(result),
          ],
        ),
      ),
    );
  }
}
