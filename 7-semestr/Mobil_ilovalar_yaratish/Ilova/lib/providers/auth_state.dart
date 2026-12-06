import 'package:flutter/foundation.dart';

import '../db/accounts_repository.dart';
import '../db/settings_repository.dart';
import '../l10n/t.dart';
import '../models/auth_account.dart';
import '../services/auth_service.dart';

class AuthState extends ChangeNotifier {
  final AccountsRepository _accounts = AccountsRepository();
  final SettingsRepository _settings = SettingsRepository();

  bool loading = true;
  List<AuthAccount> accounts = [];
  String? currentId;

  bool get hasAccounts => accounts.isNotEmpty;

  AuthAccount? get current {
    for (final a in accounts) {
      if (a.id == currentId) return a;
    }
    return null;
  }

  AuthAccount? findByLogin(String login) {
    final norm = AuthService.normalizeLogin(login);
    for (final a in accounts) {
      if (a.login == norm) return a;
    }
    return null;
  }

  Future<void> init() async {
    accounts = await _accounts.loadAll();
    final id = await _settings.get(SettingsRepository.keyCurrentUser);
    currentId = accounts.any((a) => a.id == id) ? id : null;
    loading = false;
    notifyListeners();
  }

  Future<String?> register({
    required String name,
    required String login,
    required String password,
    required T t,
  }) async {
    if (findByLogin(login) != null) {
      return t('Bu login band, boshqasini tanlang',
          'Этот логин занят, выберите другой');
    }

    final salt = AuthService.newSalt();
    final acc = AuthAccount(
      id: AuthService.newId(),
      name: name.trim(),
      login: AuthService.normalizeLogin(login),
      salt: salt,
      hash: AuthService.hashPassword(password, salt),
    );
    await _accounts.insert(acc);
    await _settings.set(SettingsRepository.keyCurrentUser, acc.id);
    accounts = [...accounts, acc];
    currentId = acc.id;
    notifyListeners();
    return null;
  }

  Future<bool> signIn(String login, String password) async {
    final acc = findByLogin(login);
    if (acc == null || !AuthService.verify(password, acc)) return false;
    await _settings.set(SettingsRepository.keyCurrentUser, acc.id);
    currentId = acc.id;
    notifyListeners();
    return true;
  }

  Future<void> signOut() async {
    await _settings.set(SettingsRepository.keyCurrentUser, null);
    currentId = null;
    notifyListeners();
  }

  Future<void> deleteAccount(String id) async {
    await _accounts.delete(id);
    accounts = accounts.where((a) => a.id != id).toList();
    if (currentId == id) {
      await _settings.set(SettingsRepository.keyCurrentUser, null);
      currentId = null;
    }
    notifyListeners();
  }
}
