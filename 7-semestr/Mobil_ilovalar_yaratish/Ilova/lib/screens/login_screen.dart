import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../providers/auth_state.dart';
import '../widgets/language_button.dart';
import '../widgets/password_field.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key, required this.onSwitch});

  final VoidCallback onSwitch;

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _login = TextEditingController();
  final _password = TextEditingController();
  bool _busy = false;
  String? _error;

  @override
  void dispose() {
    _login.dispose();
    _password.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() {
      _busy = true;
      _error = null;
    });
    final ok = await context
        .read<AuthState>()
        .signIn(_login.text, _password.text);

    if (!ok && mounted) {
      setState(() {
        _busy = false;
        _error = context.tRead('Login yoki parol noto\'g\'ri', 'Неверный логин или пароль');
      });
    }
  }

  Future<void> _forgot() async {
    final auth = context.read<AuthState>();
    final acc = auth.findByLogin(_login.text);
    if (acc == null) {
      setState(() => _error = context.tRead(
          'Avval o\'z loginingizni kiriting', 'Сначала введите свой логин'));
      return;
    }
    final t = context.tRead;
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(t('Parolni unutdingizmi?', 'Забыли пароль?')),
        content: Text(
          t(
            'Parolni tiklab bo\'lmaydi. Davom etsangiz "${acc.login}" hisobi '
                'va uning barcha ma\'lumotlari (qadamlar, mashqlar, profil) '
                'o\'chiriladi. Keyin yangi hisob yaratishingiz mumkin.',
            'Пароль восстановить нельзя. Если продолжить, аккаунт '
                '"${acc.login}" и все его данные (шаги, тренировки, профиль) '
                'будут удалены. Затем можно создать новый аккаунт.',
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(ctx, false),
            child: Text(t('Bekor qilish', 'Отмена')),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(ctx, true),
            child: Text(t('Hisobni o\'chirish', 'Удалить аккаунт')),
          ),
        ],
      ),
    );
    if (confirmed == true) {
      await auth.deleteAccount(acc.id);
      if (mounted) {
        setState(() {
          _error = null;
          _password.clear();
        });
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final hasAccounts = context.select<AuthState, bool>((s) => s.hasAccounts);

    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        actions: const [LanguageButton()],
      ),
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 420),
              child: Form(
                key: _formKey,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Icon(
                      Icons.directions_run,
                      size: 72,
                      color: theme.colorScheme.primary,
                    ),
                    const SizedBox(height: 12),
                    Text(
                      t('Faollik monitoringi', 'Мониторинг активности'),
                      textAlign: TextAlign.center,
                      style: theme.textTheme.headlineSmall
                          ?.copyWith(fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      t('Hisobingizga kiring', 'Войдите в аккаунт'),
                      textAlign: TextAlign.center,
                      style: theme.textTheme.bodyLarge,
                    ),
                    if (!hasAccounts) ...[
                      const SizedBox(height: 12),
                      Card(
                        color: theme.colorScheme.secondaryContainer,
                        child: Padding(
                          padding: const EdgeInsets.all(12),
                          child: Text(
                            t(
                              'Bu qurilmada hali hisob yo\'q. '
                                  'Avval ro\'yxatdan o\'ting.',
                              'На этом устройстве ещё нет аккаунтов. '
                                  'Сначала зарегистрируйтесь.',
                            ),
                            style: TextStyle(
                              color: theme.colorScheme.onSecondaryContainer,
                            ),
                          ),
                        ),
                      ),
                    ],
                    const SizedBox(height: 24),
                    TextFormField(
                      controller: _login,
                      textInputAction: TextInputAction.next,
                      autocorrect: false,
                      decoration: InputDecoration(
                        labelText: t('Login', 'Логин'),
                        prefixIcon: const Icon(Icons.alternate_email),
                        border: const OutlineInputBorder(),
                      ),
                      validator: (v) => (v ?? '').trim().isEmpty
                          ? t('Loginni kiriting', 'Введите логин')
                          : null,
                    ),
                    const SizedBox(height: 12),
                    PasswordField(
                      controller: _password,
                      label: t('Parol', 'Пароль'),
                      textInputAction: TextInputAction.done,
                      onSubmitted: (_) => _submit(),
                      validator: (v) =>
                          (v ?? '').isEmpty ? t('Parolni kiriting', 'Введите пароль') : null,
                    ),
                    if (_error != null) ...[
                      const SizedBox(height: 12),
                      Text(
                        _error!,
                        textAlign: TextAlign.center,
                        style: TextStyle(color: theme.colorScheme.error),
                      ),
                    ],
                    const SizedBox(height: 20),
                    FilledButton(
                      onPressed: _busy ? null : _submit,
                      child: _busy
                          ? const SizedBox(
                              width: 20,
                              height: 20,
                              child: CircularProgressIndicator(strokeWidth: 2),
                            )
                          : Text(t('Kirish', 'Войти')),
                    ),
                    const SizedBox(height: 8),
                    TextButton(
                      onPressed: _busy ? null : widget.onSwitch,
                      child: Text(t('Hisobingiz yo\'qmi? Ro\'yxatdan o\'ting',
                          'Нет аккаунта? Зарегистрируйтесь')),
                    ),
                    TextButton(
                      onPressed: _busy ? null : _forgot,
                      child: Text(t('Parolni unutdingizmi?', 'Забыли пароль?')),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
