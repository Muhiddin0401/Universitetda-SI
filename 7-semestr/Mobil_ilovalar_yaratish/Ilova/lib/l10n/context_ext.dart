import 'package:flutter/widgets.dart';
import 'package:provider/provider.dart';

import '../providers/lang_state.dart';
import 't.dart';

extension TranslateContext on BuildContext {

  T get t => watch<LangState>().t;

  T get tRead => read<LangState>().t;
}
