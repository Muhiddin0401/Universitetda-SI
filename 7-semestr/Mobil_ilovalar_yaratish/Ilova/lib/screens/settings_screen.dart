import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../l10n/t.dart';
import '../providers/app_state.dart';
import '../providers/auth_state.dart';
import '../providers/lang_state.dart';
import '../providers/theme_state.dart';
import '../utils/calc.dart';
import '../utils/format.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  final _formKey = GlobalKey<FormState>();
  late final TextEditingController _name;
  late final TextEditingController _weight;
  late final TextEditingController _height;

  @override
  void initState() {
    super.initState();
    final p = context.read<AppState>().profile;
    _name = TextEditingController(text: p.name);
    _weight = TextEditingController(text: _num(p.weightKg));
    _height = TextEditingController(text: _num(p.heightCm));
  }

  static String _num(double v) =>
      v == v.roundToDouble() ? v.round().toString() : v.toString();

  @override
  void dispose() {
    _name.dispose();
    _weight.dispose();
    _height.dispose();
    super.dispose();
  }

  double? _parse(String s) => double.tryParse(s.trim().replaceAll(',', '.'));

  Future<void> _saveProfile() async {
    if (!_formKey.currentState!.validate()) return;
    final app = context.read<AppState>();
    final t = context.tRead;
    final messenger = ScaffoldMessenger.of(context);
    await app.updateProfile(
      app.profile.copyWith(
        name: _name.text.trim(),
        weightKg: _parse(_weight.text),
        heightCm: _parse(_height.text),
        completed: true,
      ),
    );
    if (!mounted) return;
    FocusScope.of(context).unfocus();
    messenger.showSnackBar(
      SnackBar(content: Text(t('Profil saqlandi', 'Профиль сохранён'))),
    );
  }

  Future<void> _signOut() async {
    final auth = context.read<AuthState>();
    final nav = Navigator.of(context);
    nav.popUntil((r) => r.isFirst);
    await auth.signOut();
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final app = context.watch<AppState>();
    final lang = context.watch<LangState>();
    final themeState = context.watch<ThemeState>();
    final auth = context.watch<AuthState>();

    final w = _parse(_weight.text);
    final h = _parse(_height.text);
    final bmi = (w != null && h != null && w > 0 && h > 0)
        ? Calc.bmi(w, h)
        : null;

    return Scaffold(
      appBar: AppBar(title: Text(t('Sozlamalar', 'Настройки'))),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(t('Profil', 'Профиль'), style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          Form(
            key: _formKey,
            child: Column(
              children: [
                TextFormField(
                  controller: _name,
                  textCapitalization: TextCapitalization.words,
                  decoration: InputDecoration(
                    labelText: t('Ism', 'Имя'),
                    prefixIcon: const Icon(Icons.person_outline),
                    border: const OutlineInputBorder(),
                  ),
                ),
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: TextFormField(
                        controller: _weight,
                        keyboardType: const TextInputType.numberWithOptions(
                            decimal: true),
                        onChanged: (_) => setState(() {}),
                        decoration: InputDecoration(
                          labelText: t('Vazn (kg)', 'Вес (кг)'),
                          border: const OutlineInputBorder(),
                        ),
                        validator: (v) {
                          final n = _parse(v ?? '');
                          if (n == null || n < 20 || n > 300) {
                            return t('20–300', '20–300');
                          }
                          return null;
                        },
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextFormField(
                        controller: _height,
                        keyboardType: const TextInputType.numberWithOptions(
                            decimal: true),
                        onChanged: (_) => setState(() {}),
                        decoration: InputDecoration(
                          labelText: t('Bo\'y (sm)', 'Рост (см)'),
                          border: const OutlineInputBorder(),
                        ),
                        validator: (v) {
                          final n = _parse(v ?? '');
                          if (n == null || n < 80 || n > 250) {
                            return t('80–250', '80–250');
                          }
                          return null;
                        },
                      ),
                    ),
                  ],
                ),
                if (bmi != null) ...[
                  const SizedBox(height: 8),
                  Align(
                    alignment: Alignment.centerLeft,
                    child: Text(
                      'BMI: ${formatDouble(bmi, 1)} — ${Calc.bmiCategory(bmi, t)}',
                      style: theme.textTheme.bodyMedium,
                    ),
                  ),
                ],
                const SizedBox(height: 12),
                SizedBox(
                  width: double.infinity,
                  child: FilledButton.icon(
                    onPressed: _saveProfile,
                    icon: const Icon(Icons.check),
                    label: Text(t('Saqlash', 'Сохранить')),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 24),
          Text(t('Til', 'Язык'), style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          SegmentedButton<AppLang>(
            segments: const [
              ButtonSegment(value: AppLang.ru, label: Text('Русский')),
              ButtonSegment(value: AppLang.uz, label: Text('O\'zbekcha')),
            ],
            selected: {lang.lang},
            onSelectionChanged: (s) => lang.setLang(s.first),
          ),
          const SizedBox(height: 24),
          Text(t('Mavzu', 'Тема оформления'), style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          SegmentedButton<ThemeMode>(
            segments: [
              ButtonSegment(
                value: ThemeMode.light,
                icon: const Icon(Icons.light_mode),
                label: Text(t('Kunduzgi', 'День')),
              ),
              ButtonSegment(
                value: ThemeMode.dark,
                icon: const Icon(Icons.dark_mode),
                label: Text(t('Tungi', 'Ночь')),
              ),
              ButtonSegment(
                value: ThemeMode.system,
                icon: const Icon(Icons.brightness_auto),
                label: Text(t('Tizim', 'Система')),
              ),
            ],
            selected: {themeState.mode},
            onSelectionChanged: (s) => themeState.setMode(s.first),
          ),
          const SizedBox(height: 24),
          Text(t('Hisob', 'Аккаунт'), style: theme.textTheme.titleMedium),
          const SizedBox(height: 8),
          Card(
            child: ListTile(
              leading: const Icon(Icons.account_circle_outlined),
              title: Text(auth.current?.name ?? ''),
              subtitle: Text('@${auth.current?.login ?? ''}'),
            ),
          ),
          const SizedBox(height: 8),
          OutlinedButton.icon(
            onPressed: _signOut,
            icon: const Icon(Icons.logout),
            label: Text(t('Chiqish', 'Выйти')),
          ),
          const SizedBox(height: 16),
          Text(
            t(
              'Barcha ma\'lumotlar faqat shu qurilmada (SQLite) saqlanadi, internet talab qilinmaydi.',
              'Все данные хранятся только на этом устройстве (SQLite), интернет не требуется.',
            ),
            style: theme.textTheme.bodySmall,
          ),
          const SizedBox(height: 4),
          Text(
            '${t('Versiya', 'Версия')} 1.1.0 • ${app.profile.name.isEmpty ? '' : app.profile.name}',
            style: theme.textTheme.bodySmall,
          ),
        ],
      ),
    );
  }
}
