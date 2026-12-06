class AuthAccount {
  const AuthAccount({
    required this.id,
    required this.name,
    required this.login,
    required this.salt,
    required this.hash,
  });

  final String id;
  final String name;
  final String login;
  final String salt;
  final String hash;

  Map<String, Object?> toMap() => {
        'id': id,
        'name': name,
        'login': login,
        'salt': salt,
        'hash': hash,
        'created_at': DateTime.now().toIso8601String(),
      };

  factory AuthAccount.fromMap(Map<String, Object?> m) => AuthAccount(
        id: m['id'] as String,
        name: (m['name'] as String?) ?? '',
        login: m['login'] as String,
        salt: m['salt'] as String,
        hash: m['hash'] as String,
      );
}
