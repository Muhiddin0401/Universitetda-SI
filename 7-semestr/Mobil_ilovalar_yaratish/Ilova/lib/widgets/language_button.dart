import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../l10n/t.dart';
import '../providers/lang_state.dart';

class LanguageButton extends StatelessWidget {
  const LanguageButton({super.key});

  @override
  Widget build(BuildContext context) {
    final lang = context.watch<LangState>();
    return PopupMenuButton<AppLang>(
      tooltip: context.t('Til', 'Язык'),
      icon: const Icon(Icons.language),
      initialValue: lang.lang,
      onSelected: lang.setLang,
      itemBuilder: (_) => const [
        PopupMenuItem(value: AppLang.ru, child: Text('Русский')),
        PopupMenuItem(value: AppLang.uz, child: Text('O\'zbekcha')),
      ],
    );
  }
}
