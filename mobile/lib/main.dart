import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'providers/delli_provider.dart';
import 'screens/home_screen.dart';

void main() {
  runApp(const DelliApp());
}

class DelliApp extends StatelessWidget {
  const DelliApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => DelliProvider()),
      ],
      child: MaterialApp(
        title: 'DELLI',
        debugShowCheckedModeBanner: false,
        theme: ThemeData(
          useMaterial3: true,
          colorScheme: ColorScheme.fromSeed(
            seedColor: const Color(0xFF6366F1),
            brightness: Brightness.light,
          ),
        ),
        darkTheme: ThemeData(
          useMaterial3: true,
          colorScheme: ColorScheme.fromSeed(
            seedColor: const Color(0xFF6366F1),
            brightness: Brightness.dark,
          ),
        ),
        themeMode: ThemeMode.system,
        home: const HomeScreen(),
      ),
    );
  }
}
