import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import 'providers/app_state.dart';
import 'providers/auth_state.dart';
import 'providers/theme_state.dart';
import 'screens/auth_gate.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(
    MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => ThemeState()..init()),
        ChangeNotifierProvider(create: (_) => AuthState()..init()),
      ],
      child: const FaollikApp(),
    ),
  );
}

class FaollikApp extends StatelessWidget {
  const FaollikApp({super.key});

  @override
  Widget build(BuildContext context) {
    final themeMode = context.select<ThemeState, ThemeMode>((s) => s.mode);
    return MaterialApp(
      title: 'Faollik monitoringi',
      debugShowCheckedModeBanner: false,
      themeMode: themeMode,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF2E7D32),
          brightness: Brightness.light,
        ),
      ),
      darkTheme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF2E7D32),
          brightness: Brightness.dark,
        ),
      ),
      // AppState navigatsiya (Navigator) ustida bo'lishi kerak, aks holda
      // push qilingan sahifalar (masalan, "Mashq qo'shish") uni ko'rmaydi.
      builder: (context, child) {
        final auth = context.watch<AuthState>();
        final acc = auth.current;
        if (auth.loading || acc == null) return child!;
        return ChangeNotifierProvider<AppState>(
          key: ValueKey(acc.id),
          create: (_) => AppState(uid: acc.id, initialName: acc.name)..init(),
          child: child!,
        );
      },
      home: const AuthGate(),
    );
  }
}
