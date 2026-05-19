import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
  // Use 10.0.2.2 for Android Emulator, 127.0.0.1 for iOS Simulator/Web/Windows
  static const String baseUrl = 'http://127.0.0.1:8000/api/v1';

  Future<Map<String, dynamic>> getWeatherInsights(String location) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/weather/insights?location=$location'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to load weather insights: ${response.statusCode}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }
}
