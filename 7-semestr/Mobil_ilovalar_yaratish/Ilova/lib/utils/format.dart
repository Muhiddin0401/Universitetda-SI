import '../l10n/t.dart';

const List<String> _monthsUz = [
  'yanvar',
  'fevral',
  'mart',
  'aprel',
  'may',
  'iyun',
  'iyul',
  'avgust',
  'sentabr',
  'oktabr',
  'noyabr',
  'dekabr',
];

const List<String> _monthsRu = [
  'января',
  'февраля',
  'марта',
  'апреля',
  'мая',
  'июня',
  'июля',
  'августа',
  'сентября',
  'октября',
  'ноября',
  'декабря',
];

const List<String> _weekdaysShortUz = ['Du', 'Se', 'Ch', 'Pa', 'Ju', 'Sh', 'Ya'];
const List<String> _weekdaysShortRu = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'];

const List<String> _weekdaysUz = [
  'Dushanba',
  'Seshanba',
  'Chorshanba',
  'Payshanba',
  'Juma',
  'Shanba',
  'Yakshanba',
];

const List<String> _weekdaysRu = [
  'Понедельник',
  'Вторник',
  'Среда',
  'Четверг',
  'Пятница',
  'Суббота',
  'Воскресенье',
];

String dayKey(DateTime d) {
  final m = d.month.toString().padLeft(2, '0');
  final day = d.day.toString().padLeft(2, '0');
  return '${d.year.toString().padLeft(4, '0')}-$m-$day';
}

DateTime dateOnly(DateTime d) => DateTime(d.year, d.month, d.day);

DateTime daysBefore(DateTime d, int n) => DateTime(d.year, d.month, d.day - n);

bool isSameDay(DateTime a, DateTime b) =>
    a.year == b.year && a.month == b.month && a.day == b.day;

String formatDate(DateTime d, T t) {
  final month = t.isRu ? _monthsRu[d.month - 1] : _monthsUz[d.month - 1];
  return '${d.day} $month ${d.year}';
}

String formatDateWithWeekday(DateTime d, T t) {
  final wd = t.isRu ? _weekdaysRu[d.weekday - 1] : _weekdaysUz[d.weekday - 1];
  final month = t.isRu ? _monthsRu[d.month - 1] : _monthsUz[d.month - 1];
  return '$wd, ${d.day} $month';
}

String weekdayShort(DateTime d, T t) =>
    t.isRu ? _weekdaysShortRu[d.weekday - 1] : _weekdaysShortUz[d.weekday - 1];

String weekdayLong(DateTime d, T t) =>
    t.isRu ? _weekdaysRu[d.weekday - 1] : _weekdaysUz[d.weekday - 1];

String formatTime(DateTime d) =>
    '${d.hour.toString().padLeft(2, '0')}:${d.minute.toString().padLeft(2, '0')}';

String formatHm(int hour, int minute) =>
    '${hour.toString().padLeft(2, '0')}:${minute.toString().padLeft(2, '0')}';

String formatDuration(Duration d) {
  final h = d.inHours;
  final m = (d.inMinutes % 60).toString().padLeft(2, '0');
  final s = (d.inSeconds % 60).toString().padLeft(2, '0');
  return h > 0 ? '$h:$m:$s' : '$m:$s';
}

String formatInt(int n) {
  final s = n.abs().toString();
  final buf = StringBuffer();
  for (var i = 0; i < s.length; i++) {
    if (i > 0 && (s.length - i) % 3 == 0) buf.write(' ');
    buf.write(s[i]);
  }
  return n < 0 ? '-$buf' : buf.toString();
}

String formatDouble(double v, [int digits = 1]) => v.toStringAsFixed(digits);

String greetingFor(DateTime now, T t) {
  final h = now.hour;
  if (h < 5) return t('Xayrli tun', 'Доброй ночи');
  if (h < 12) return t('Xayrli tong', 'Доброе утро');
  if (h < 18) return t('Xayrli kun', 'Добрый день');
  return t('Xayrli kech', 'Добрый вечер');
}
