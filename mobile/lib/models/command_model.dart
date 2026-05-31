class CommandResult {
  final String action;
  final String response;
  final Map<String, dynamic> data;

  CommandResult({
    required this.action,
    required this.response,
    this.data = const {},
  });
}

class Command {
  final String id;
  final String name;
  final List<String> triggers;
  final String response;
  final Function? action;

  Command({
    required this.id,
    required this.name,
    required this.triggers,
    required this.response,
    this.action,
  });
}
