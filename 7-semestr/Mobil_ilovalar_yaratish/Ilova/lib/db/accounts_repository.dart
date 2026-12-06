import '../models/auth_account.dart';
import 'app_database.dart';

class AccountsRepository {
  Future<List<AuthAccount>> loadAll() async {
    final db = await AppDatabase.instance.db;
    final rows = await db.query('accounts', orderBy: 'created_at ASC');
    return rows.map(AuthAccount.fromMap).toList();
  }

  Future<void> insert(AuthAccount account) async {
    final db = await AppDatabase.instance.db;
    await db.insert('accounts', account.toMap());
  }

  Future<void> delete(String id) async {
    final db = await AppDatabase.instance.db;
    await db.delete('accounts', where: 'id = ?', whereArgs: [id]);
  }
}
