class Transaction {
  final String userId;
  final String type;
  final double amount;
  final String receiver;

  const Transaction({
    required this.userId,
    required this.type,
    required this.amount,
    required this.receiver,
  });

  Map<String, dynamic> toJson() {
    return {
      "user_id": userId,
      "transaction_type": type,
      "amount": amount,
      "receiver": receiver,
    };
  }
}
