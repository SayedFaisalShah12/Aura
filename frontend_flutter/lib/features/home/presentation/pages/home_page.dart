import 'dart:ui';
import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import '../bloc/weather_bloc.dart';
import '../bloc/weather_event.dart';
import '../bloc/weather_state.dart';
import '../../../../dependency_injection.dart';

class HomePage extends StatelessWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return BlocProvider(
      create: (_) => sl<WeatherBloc>()..add(const FetchCurrentWeather(lat: 51.5074, lon: -0.1278)), // Default London weather
      child: const HomeView(),
    );
  }
}

class HomeView extends StatefulWidget {
  const HomeView({super.key});

  @override
  State<HomeView> createState() => _HomeViewState();
}

class _HomeViewState extends State<HomeView> {
  final TextEditingController _latController = TextEditingController(text: "51.5074");
  final TextEditingController _lonController = TextEditingController(text: "-0.1278");

  @override
  void dispose() {
    _latController.dispose();
    _lonController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Stack(
        children: [
          // Background glowing orbs
          Positioned(
            top: -100,
            right: -50,
            child: _buildGlowingOrb(180, Colors.deepPurple.withOpacity(0.5)),
          ),
          Positioned(
            bottom: -50,
            left: -50,
            child: _buildGlowingOrb(220, Colors.cyan.withOpacity(0.4)),
          ),
          Positioned(
            top: 250,
            left: 100,
            child: _buildGlowingOrb(120, Colors.blueAccent.withOpacity(0.35)),
          ),
          // Main scrollable body
          SafeArea(
            child: CustomScrollView(
              physics: const BouncingScrollPhysics(),
              slivers: [
                SliverAppBar(
                  expandedHeight: 80.0,
                  floating: false,
                  pinned: true,
                  backgroundColor: Colors.transparent,
                  elevation: 0,
                  flexibleSpace: FlexibleSpaceBar(
                    title: Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        const Icon(Icons.cloud_queue, color: Colors.cyan, size: 24),
                        const SizedBox(width: 8),
                        Text(
                          'Aura Weather Intelligence',
                          style: TextStyle(
                            color: Colors.white.withOpacity(0.95),
                            fontWeight: FontWeight.bold,
                            fontSize: 20,
                            letterSpacing: 0.8,
                          ),
                        ),
                      ],
                    ),
                    centerTitle: true,
                  ),
                ),
                SliverPadding(
                  padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 10),
                  sliver: SliverList(
                    delegate: SliverChildListDelegate([
                      // Inputs
                      _buildGlassContainer(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              "Coordinate Intelligence Lookup",
                              style: TextStyle(
                                color: Colors.cyan.shade300,
                                fontWeight: FontWeight.w600,
                                letterSpacing: 0.5,
                              ),
                            ),
                            const SizedBox(height: 12),
                            Row(
                              children: [
                                Expanded(
                                  child: _buildTextField(
                                    controller: _latController,
                                    label: "Latitude",
                                    icon: Icons.location_on_outlined,
                                  ),
                                ),
                                const SizedBox(width: 12),
                                Expanded(
                                  child: _buildTextField(
                                    controller: _lonController,
                                    label: "Longitude",
                                    icon: Icons.explore_outlined,
                                  ),
                                ),
                              ],
                            ),
                            const SizedBox(height: 14),
                            SizedBox(
                              width: double.infinity,
                              child: _buildGlassButton(
                                context: context,
                                text: "Scan Atmospheric Data",
                                icon: Icons.radar_outlined,
                                onPressed: () {
                                  final lat = double.tryParse(_latController.text) ?? 51.5074;
                                  final lon = double.tryParse(_lonController.text) ?? -0.1278;
                                  context.read<WeatherBloc>().add(FetchCurrentWeather(lat: lat, lon: lon));
                                },
                              ),
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(height: 24),

                      // BLoC weather state
                      BlocBuilder<WeatherBloc, WeatherState>(
                        builder: (context, state) {
                          if (state is WeatherLoading) {
                            return SizedBox(
                              height: 300,
                              child: Center(
                                child: Column(
                                  mainAxisAlignment: MainAxisAlignment.center,
                                  children: [
                                    const CircularProgressIndicator(color: Colors.cyan),
                                    const SizedBox(height: 16),
                                    Text(
                                      "Synchronizing satellite nodes...",
                                      style: TextStyle(
                                        color: Colors.white.withOpacity(0.6),
                                        fontSize: 14,
                                        letterSpacing: 0.5,
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                            );
                          } else if (state is WeatherLoaded) {
                            final weather = state.weather;
                            return Column(
                              children: [
                                // Main weather glassmorphism card
                                _buildGlassContainer(
                                  padding: const EdgeInsets.all(24),
                                  child: Column(
                                    children: [
                                      Row(
                                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                                        children: [
                                          Column(
                                            crossAxisAlignment: CrossAxisAlignment.start,
                                            children: [
                                              Text(
                                                weather.locationName.toUpperCase(),
                                                style: TextStyle(
                                                  color: Colors.cyan.shade300,
                                                  fontWeight: FontWeight.bold,
                                                  letterSpacing: 1.5,
                                                  fontSize: 12,
                                                ),
                                              ),
                                              const SizedBox(height: 4),
                                              Text(
                                                weather.conditionText,
                                                style: const TextStyle(
                                                  color: Colors.white,
                                                  fontSize: 22,
                                                  fontWeight: FontWeight.w600,
                                                ),
                                              ),
                                            ],
                                          ),
                                          Icon(
                                            weather.isDay ? Icons.wb_sunny_outlined : Icons.nights_stay_outlined,
                                            size: 48,
                                            color: weather.isDay ? Colors.orangeAccent : Colors.lightBlueAccent,
                                          ),
                                        ],
                                      ),
                                      const SizedBox(height: 32),
                                      Row(
                                        crossAxisAlignment: CrossAxisAlignment.start,
                                        mainAxisAlignment: MainAxisAlignment.center,
                                        children: [
                                          Text(
                                            "${weather.temperatureC.round()}",
                                            style: const TextStyle(
                                              fontSize: 90,
                                              fontWeight: FontWeight.w100,
                                              color: Colors.white,
                                              height: 1.0,
                                            ),
                                          ),
                                          Text(
                                            "°C",
                                            style: TextStyle(
                                              fontSize: 28,
                                              fontWeight: FontWeight.w300,
                                              color: Colors.cyan.shade200,
                                            ),
                                          ),
                                        ],
                                      ),
                                      const SizedBox(height: 16),
                                      Text(
                                        "FEELS LIKE ${weather.feelsLikeC.round()}°C",
                                        style: TextStyle(
                                          color: Colors.white.withOpacity(0.5),
                                          fontWeight: FontWeight.w600,
                                          fontSize: 12,
                                          letterSpacing: 1.0,
                                        ),
                                      ),
                                      const SizedBox(height: 32),
                                      const Divider(color: Colors.white10),
                                      const SizedBox(height: 16),
                                      Row(
                                        mainAxisAlignment: MainAxisAlignment.spaceAround,
                                        children: [
                                          _buildDetailCol(
                                            Icons.air_outlined,
                                            "${weather.windKph} km/h",
                                            "WIND",
                                          ),
                                          _buildDetailCol(
                                            Icons.water_drop_outlined,
                                            "${weather.humidity}%",
                                            "HUMIDITY",
                                          ),
                                        ],
                                      ),
                                    ],
                                  ),
                                ),
                                const SizedBox(height: 24),
                                // Real-time AI Insight Box
                                _buildGlassContainer(
                                  child: Column(
                                    crossAxisAlignment: CrossAxisAlignment.start,
                                    children: [
                                      Row(
                                        children: [
                                          const Icon(Icons.psychology_outlined, color: Colors.purpleAccent, size: 28),
                                          const SizedBox(width: 8),
                                          Text(
                                            "Cognitive AI Insight",
                                            style: TextStyle(
                                              fontSize: 16,
                                              fontWeight: FontWeight.bold,
                                              color: Colors.white.withOpacity(0.9),
                                            ),
                                          ),
                                        ],
                                      ),
                                      const SizedBox(height: 16),
                                      Text(
                                        _generateAiInsightTip(weather.temperatureC, weather.conditionText),
                                        style: TextStyle(
                                          fontSize: 14,
                                          color: Colors.white.withOpacity(0.85),
                                          height: 1.5,
                                        ),
                                      ),
                                    ],
                                  ),
                                ),
                              ],
                            );
                          } else if (state is WeatherError) {
                            return SizedBox(
                              height: 300,
                              child: _buildGlassContainer(
                                child: Center(
                                  child: Column(
                                    mainAxisAlignment: MainAxisAlignment.center,
                                    children: [
                                      const Icon(Icons.error_outline_outlined, color: Colors.redAccent, size: 48),
                                      const SizedBox(height: 16),
                                      Text(
                                        "Satellite Uplink Failed",
                                        style: TextStyle(
                                          color: Colors.white.withOpacity(0.9),
                                          fontWeight: FontWeight.bold,
                                          fontSize: 18,
                                        ),
                                      ),
                                      const SizedBox(height: 8),
                                      Text(
                                        state.message,
                                        textAlign: TextAlign.center,
                                        style: TextStyle(
                                          color: Colors.white.withOpacity(0.55),
                                          fontSize: 12,
                                        ),
                                      ),
                                    ],
                                  ),
                                ),
                              ),
                            );
                          }
                          return const SizedBox();
                        },
                      ),
                      const SizedBox(height: 50),
                    ]),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildGlowingOrb(double radius, Color color) {
    return Container(
      width: radius * 2,
      height: radius * 2,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        gradient: RadialGradient(
          colors: [
            color,
            color.withOpacity(0.1),
            Colors.transparent,
          ],
        ),
      ),
    );
  }

  Widget _buildGlassContainer({required Widget child, EdgeInsetsGeometry? padding}) {
    return ClipRRect(
      borderRadius: BorderRadius.circular(24),
      child: BackdropFilter(
        filter: ImageFilter.blur(sigmaX: 16, sigmaY: 16),
        child: Container(
          padding: padding ?? const EdgeInsets.all(20),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(24),
            border: Border.all(
              color: Colors.white.withOpacity(0.08),
              width: 1.0,
            ),
            gradient: LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomRight,
              colors: [
                Colors.white.withOpacity(0.05),
                Colors.white.withOpacity(0.01),
              ],
            ),
          ),
          child: child,
        ),
      ),
    );
  }

  Widget _buildTextField({
    required TextEditingController controller,
    required String label,
    required IconData icon,
  }) {
    return Container(
      decoration: BoxDecoration(
        color: Colors.white.withOpacity(0.03),
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: Colors.white10),
      ),
      child: TextField(
        controller: controller,
        style: const TextStyle(color: Colors.white, fontSize: 14),
        decoration: InputDecoration(
          labelText: label,
          labelStyle: TextStyle(color: Colors.white.withOpacity(0.4), fontSize: 13),
          prefixIcon: Icon(icon, color: Colors.cyan.shade300, size: 20),
          border: InputBorder.none,
          contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        ),
        keyboardType: const TextInputType.numberWithOptions(decimal: true),
      ),
    );
  }

  Widget _buildGlassButton({
    required BuildContext context,
    required String text,
    required IconData icon,
    required VoidCallback onPressed,
  }) {
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(16),
        gradient: LinearGradient(
          colors: [
            Colors.cyan.withOpacity(0.35),
            Colors.purpleAccent.withOpacity(0.2),
          ],
        ),
        border: Border.all(color: Colors.cyan.withOpacity(0.2)),
      ),
      child: Material(
        color: Colors.transparent,
        child: InkWell(
          onTap: onPressed,
          borderRadius: BorderRadius.circular(16),
          child: Padding(
            padding: const EdgeInsets.symmetric(vertical: 14),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(icon, color: Colors.white, size: 20),
                const SizedBox(width: 8),
                Text(
                  text,
                  style: const TextStyle(
                    color: Colors.white,
                    fontWeight: FontWeight.bold,
                    letterSpacing: 0.5,
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildDetailCol(IconData icon, String value, String title) {
    return Column(
      children: [
        Icon(icon, color: Colors.cyan.shade200, size: 24),
        const SizedBox(height: 8),
        Text(
          value,
          style: const TextStyle(
            color: Colors.white,
            fontSize: 16,
            fontWeight: FontWeight.bold,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          title,
          style: TextStyle(
            color: Colors.white.withOpacity(0.4),
            fontSize: 10,
            fontWeight: FontWeight.w600,
            letterSpacing: 1.0,
          ),
        ),
      ],
    );
  }

  String _generateAiInsightTip(double temp, String condition) {
    final cleanCond = condition.toLowerCase();
    if (cleanCond.contains("rain") || cleanCond.contains("drizzle")) {
      return "Heavy moisture detected. Wear a waterproof shell jacket, keep an umbrella nearby, and restrict rapid driving due to compromised street friction.";
    } else if (temp < 10) {
      return "Sub-thermal condition detected. Layer with insulated garments (merino wool or down). Hydrate warm liquids and limit unprotected wind exposure.";
    } else if (temp > 28) {
      return "Elevated thermal index. High perspiration expected. Keep a dynamic hydration rate (min 350ml/hr) and optimize ventilation or direct sunlight shelters.";
    } else {
      return "Nominal atmospheric conditions. Ideal for locomotion and outdoor exposure. Standard light garments are fully recommended.";
    }
  }
}
