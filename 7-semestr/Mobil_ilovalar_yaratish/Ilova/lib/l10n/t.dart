import 'package:flutter/material.dart';

enum AppLang { uz, ru }

class T {
  const T(this.lang);

  final AppLang lang;

  bool get isRu => lang == AppLang.ru;

  String call(String uz, String ru) => isRu ? ru : uz;

  Locale get locale => Locale(isRu ? 'ru' : 'uz');
}
