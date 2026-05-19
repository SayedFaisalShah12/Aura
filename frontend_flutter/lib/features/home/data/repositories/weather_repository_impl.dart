import 'package:dartz/dartz.dart';
import '../../../../core/error/failures.dart';
import '../../domain/entities/weather.dart';
import '../../domain/repositories/weather_repository.dart';
import '../datasources/weather_remote_data_source.dart';

class WeatherRepositoryImpl implements WeatherRepository {
  final WeatherRemoteDataSource remoteDataSource;

  WeatherRepositoryImpl({required this.remoteDataSource});

  @override
  Future<Either<Failure, Weather>> getCurrentWeather(double lat, double lon) async {
    try {
      final remoteWeather = await remoteDataSource.getCurrentWeather(lat, lon);
      return Right(remoteWeather);
    } catch (e) {
      return Left(ServerFailure(e.toString()));
    }
  }
}
