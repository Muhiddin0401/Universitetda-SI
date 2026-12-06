import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:provider/provider.dart';

import 'providers/app_state.dart';
import 'providers/auth_state.dart';
import 'providers/lang_state.dart';
import 'providers/theme_state.dart';
import 'screens/auth_gate.dart';
import 'services/notification_service.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();

  try {
    await NotificationService.instance.init();
  } catch (_) {}
  runApp(
    MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => LangState()..init()),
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
    final lang = context.watch<LangState>();
    final t = lang.t;

    return MaterialApp(
      title: t('Faollik monitoringi', 'Мониторинг активности'),
      debugShowCheckedModeBanner: false,
      themeMode: themeMode,
      locale: t.locale,
      supportedLocales: const [Locale('ru'), Locale('uz')],
      localizationsDelegates: const [
        GlobalMaterialLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
      ],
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

      builder: (context, child) {
        final auth = context.watch<AuthState>();
        final acc = auth.current;
        if (auth.loading || acc == null) return child!;
        return ChangeNotifierProvider<AppState>(
          key: ValueKey(acc.id),
          create: (ctx) => AppState(
            uid: acc.id,
            lang: ctx.read<LangState>(),
            initialName: acc.name,
          )..init(),
          child: child!,
        );
      },
      home: const AuthGate(),
    );
  }
}
