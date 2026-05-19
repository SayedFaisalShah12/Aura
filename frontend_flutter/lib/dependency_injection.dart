import 'package:get_it/get_it.dart';
import 'core/network/api_client.dart';
import 'features/home/data/datasources/weather_remote_data_source.dart';
import 'features/home/data/repositories/weather_repository_impl.dart';
import 'features/home/domain/repositories/weather_repository.dart';
import 'features/home/domain/usecases/get_current_weather.dart';
import 'features/home/presentation/bloc/weather_bloc.dart';

final sl = GetIt.instance;

Future<void> init() async {
  // Core
  sl.registerLazySingleton(() => ApiClient());

  // Features - Home
  // Data sources
  sl.registerLazySingleton<WeatherRemoteDataSource>(
    () => WeatherRemoteDataSourceImpl(apiClient: sl()),
  );

  // Repository
  sl.registerLazySingleton<WeatherRepository>(
    () => WeatherRepositoryImpl(remoteDataSource: sl()),
  );

  // Use cases
  sl.registerLazySingleton(() => GetCurrentWeather(sl()));

  // BLoC
  sl.registerFactory(() => WeatherBloc(getCurrentWeather: sl()));
}
