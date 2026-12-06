import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../providers/auth_state.dart';
import '../widgets/language_button.dart';
import '../widgets/password_field.dart';

class RegisterScreen extends StatefulWidget {
  const RegisterScreen({super.key, required this.onSwitch});

  final VoidCallback onSwitch;

  @override
  State<RegisterScreen> createState() => _RegisterScreenState();
}

class _RegisterScreenState extends State<RegisterScreen> {
  final _formKey = GlobalKey<FormState>();
  final _name = TextEditingController();
  final _login = TextEditingController();
  final _password = TextEditingController();
  final _confirm = TextEditingController();
  bool _busy = false;
  String? _error;

  @override
  void dispose() {
    _name.dispose();
    _login.dispose();
    _password.dispose();
    _confirm.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() {
      _busy = true;
      _error = null;
    });
    final error = await context.read<AuthState>().register(
          name: _name.text,
          login: _login.text,
          password: _password.text,
          t: context.tRead,
        );

    if (error != null && mounted) {
      setState(() {
        _busy = false;
        _error = error;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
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
                      t('Ro\'yxatdan o\'ting', 'Регистрация'),
                      textAlign: TextAlign.center,
                      style: theme.textTheme.bodyLarge,
                    ),
                    const SizedBox(height: 24),
                    TextFormField(
                      controller: _name,
                      textCapitalization: TextCapitalization.words,
                      textInputAction: TextInputAction.next,
                      decoration: InputDecoration(
                        labelText: t('Ism', 'Имя'),
                        prefixIcon: const Icon(Icons.person_outline),
                        border: const OutlineInputBorder(),
                      ),
                      validator: (v) => (v ?? '').trim().isEmpty
                          ? t('Ismingizni kiriting', 'Введите имя')
                          : null,
                    ),
                    const SizedBox(height: 12),
                    TextFormField(
                      controller: _login,
                      textInputAction: TextInputAction.next,
                      autocorrect: false,
                      decoration: InputDecoration(
                        labelText: t('Login', 'Логин'),
                        prefixIcon: const Icon(Icons.alternate_email),
                        border: const OutlineInputBorder(),
                      ),
                      validator: (v) {
                        final s = (v ?? '').trim();
                        if (s.length < 3) return t('Kamida 3 ta belgi', 'Минимум 3 символа');
                        if (RegExp(r'\s').hasMatch(s)) {
                          return t('Bo\'sh joy bo\'lmasin', 'Без пробелов');
                        }
                        return null;
                      },
                    ),
                    const SizedBox(height: 12),
                    PasswordField(
                      controller: _password,
                      label: t('Parol', 'Пароль'),
                      textInputAction: TextInputAction.next,
                      validator: (v) =>
                          (v ?? '').length < 6
                              ? t('Kamida 6 ta belgi', 'Минимум 6 символов')
                              : null,
                    ),
                    const SizedBox(height: 12),
                    PasswordField(
                      controller: _confirm,
                      label: t('Parolni takrorlang', 'Повторите пароль'),
                      textInputAction: TextInputAction.done,
                      onSubmitted: (_) => _submit(),
                      validator: (v) =>
                          v != _password.text
                              ? t('Parollar mos kelmadi', 'Пароли не совпадают')
                              : null,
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
                          : Text(t('Ro\'yxatdan o\'tish', 'Зарегистрироваться')),
                    ),
                    const SizedBox(height: 8),
                    TextButton(
                      onPressed: _busy ? null : widget.onSwitch,
                      child: Text(t('Hisobim bor — Kirish', 'Уже есть аккаунт — Войти')),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      t('Hisob faqat shu qurilmada saqlanadi.',
                          'Аккаунт хранится только на этом устройстве.'),
                      textAlign: TextAlign.center,
                      style: theme.textTheme.bodySmall,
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
