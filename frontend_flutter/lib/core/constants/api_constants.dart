import 'package:flutter/foundation.dart';

class ApiConstants {
  static const String baseUrl = kIsWeb 
      ? 'http://localhost:8000/api/v1' 
      : 'http://10.0.2.2:8000/api/v1'; // 10.0.2.2 for Android Emulator, localhost for Web/iOS
      
  static const String currentWeather = '/weather/current';
  static const String weatherInsights = '/weather/insights';
}
