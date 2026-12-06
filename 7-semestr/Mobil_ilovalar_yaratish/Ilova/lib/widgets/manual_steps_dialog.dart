import 'package:flutter/material.dart';

import '../l10n/context_ext.dart';

class ManualStepsDialog extends StatefulWidget {
  const ManualStepsDialog({super.key});

  static Future<int?> show(BuildContext context) =>
      showDialog<int>(context: context, builder: (_) => const ManualStepsDialog());

  @override
  State<ManualStepsDialog> createState() => _ManualStepsDialogState();
}

class _ManualStepsDialogState extends State<ManualStepsDialog> {
  final _controller = TextEditingController();
  String? _error;

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _submit() {
    final v = int.tryParse(_controller.text.trim());
    if (v == null || v <= 0 || v > 100000) {
      setState(() => _error = context.tRead(
          '1 dan 100 000 gacha son kiriting', 'Введите число от 1 до 100 000'));
      return;
    }
    Navigator.pop(context, v);
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    return AlertDialog(
      title: Text(t('Qadam qo\'shish', 'Добавить шаги')),
      content: TextField(
        controller: _controller,
        autofocus: true,
        keyboardType: TextInputType.number,
        onSubmitted: (_) => _submit(),
        decoration: InputDecoration(
          labelText: t('Qadamlar soni', 'Количество шагов'),
          errorText: _error,
          border: const OutlineInputBorder(),
        ),
      ),
      actions: [
        TextButton(
          onPressed: () => Navigator.pop(context),
          child: Text(t('Bekor qilish', 'Отмена')),
        ),
        FilledButton(onPressed: _submit, child: Text(t('Qo\'shish', 'Добавить'))),
      ],
    );
  }
}
