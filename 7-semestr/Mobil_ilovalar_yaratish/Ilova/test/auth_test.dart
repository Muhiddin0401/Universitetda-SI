import 'package:faollik_monitoring/models/auth_account.dart';
import 'package:faollik_monitoring/services/auth_service.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  group('AuthService', () {
    test('bir xil parol va tuz bir xil xesh beradi', () {
      final h1 = AuthService.hashPassword('sir123', 'tuz');
      final h2 = AuthService.hashPassword('sir123', 'tuz');
      expect(h1, h2);
    });

    test('tuz o\'zgarsa xesh ham o\'zgaradi', () {
      expect(
        AuthService.hashPassword('sir123', 'tuz1'),
        isNot(AuthService.hashPassword('sir123', 'tuz2')),
      );
    });

    test('verify to\'g\'ri va noto\'g\'ri parolni ajratadi', () {
      final salt = AuthService.newSalt();
      final acc = AuthAccount(
        id: '1',
        name: 'Ali',
        login: 'ali',
        salt: salt,
        hash: AuthService.hashPassword('parol123', salt),
      );
      expect(AuthService.verify('parol123', acc), isTrue);
      expect(AuthService.verify('xato', acc), isFalse);
    });

    test('login normallashtiriladi', () {
      expect(AuthService.normalizeLogin('  AliVali '), 'alivali');
    });

    test('newSalt har safar boshqacha', () {
      expect(AuthService.newSalt(), isNot(AuthService.newSalt()));
    });

    test('AuthAccount Map aylanishi', () {
      const acc = AuthAccount(
        id: '7',
        name: 'Vali',
        login: 'vali',
        salt: 's',
        hash: 'h',
      );
      final back = AuthAccount.fromMap(acc.toMap());
      expect(back.id, '7');
      expect(back.name, 'Vali');
      expect(back.login, 'vali');
    });
  });
}
