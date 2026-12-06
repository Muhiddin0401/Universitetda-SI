import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../providers/auth_state.dart';
import 'login_screen.dart';
import 'register_screen.dart';
import 'root_shell.dart';

/// Kirgan hisob bo'lsa — asosiy ilova, aks holda — kirish / ro'yxatdan o'tish.
class AuthGate extends StatelessWidget {
  const AuthGate({super.key});

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthState>();
    if (auth.loading) {
      return const Scaffold(body: Center(child: CircularProgressIndicator()));
    }

    final acc = auth.current;
    if (acc == null) {
      return AuthFlow(startWithRegister: !auth.hasAccounts);
    }

    // AppState (har foydalanuvchi uchun alohida) main.dart dagi
    // MaterialApp.builder ichida yaratiladi.
    return const RootShell();
  }
}

/// Kirish va ro'yxatdan o'tish ekranlari o'rtasida almashish.
class AuthFlow extends StatefulWidget {
  const AuthFlow({super.key, required this.startWithRegister});

  final bool startWithRegister;

  @override
  State<AuthFlow> createState() => _AuthFlowState();
}

class _AuthFlowState extends State<AuthFlow> {
  late bool _register = widget.startWithRegister;

  @override
  Widget build(BuildContext context) {
    return _register
        ? RegisterScreen(onSwitch: () => setState(() => _register = false))
        : LoginScreen(onSwitch: () => setState(() => _register = true));
  }
}
